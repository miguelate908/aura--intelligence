"""Importación de existencias desde CSV: por SKU y nombre de bodega, todo o nada."""
import os

os.environ.setdefault("DATABASE_URL", "sqlite://")

from routers import inventory, warehouses
import test_imports as base
from test_imports import client, token

for r in (warehouses.router, inventory.router):
    if not any(getattr(x, "path", "").startswith(r.prefix) for x in base.app.routes):
        base.app.include_router(r)


def setup_function():
    base.setup_function()


def teardown_function():
    base.teardown_function()


def _company(name: str, email: str) -> dict:
    headers = token(name, email)
    assert client.post("/import/products", headers=headers, json={"rows": [
        {"sku": "T-1", "name": "Tornillo", "price": "100"},
        {"sku": "T-2", "name": "Tuerca", "price": "50"},
    ]}).status_code == 200
    assert client.post("/import/warehouses", headers=headers, json={"rows": [{"name": "Norte"}, {"name": "Sur"}]}).status_code == 200
    return headers


def _stock(headers) -> dict:
    return {(r["product_name"], r["warehouse_name"]): (r["quantity"], r["minimum_quantity"]) for r in client.get("/inventory", headers=headers).json()}


def test_requires_session():
    assert client.post("/import/inventory", json={"rows": [{"sku": "T-1", "warehouse": "Norte"}]}).status_code == 401


def test_creates_and_updates_by_sku_and_warehouse_name():
    a = _company("Empresa A", "ia@example.com")
    assert client.post("/inventory", headers=a, json={"product_id": 1, "warehouse_id": 1, "quantity": 1, "minimum_quantity": 1}).status_code == 201

    r = client.post("/import/inventory", headers=a, json={"rows": [
        {"sku": " t-1 ", "warehouse": "norte", "quantity": "1.250", "minimum_quantity": "100"},  # actualiza; miles con punto
        {"sku": "T-2", "warehouse": "Sur", "quantity": "0", "minimum_quantity": "5"},
        {"sku": "T-1", "warehouse": "Sur", "quantity": "7", "minimum_quantity": ""},  # mínimo vacío en una nueva = 0
    ]})
    assert r.status_code == 200, r.text
    assert r.json() == {"imported": 3, "created": 2, "updated": 1, "differences": [
        {"sku": "T-1", "product_name": "Tornillo", "warehouse_name": "Norte", "previous": 1, "quantity": 1250, "difference": 1249},
    ]}
    assert _stock(a) == {
        ("Tornillo", "Norte"): (1250, 100),
        ("Tuerca", "Sur"): (0, 5),
        ("Tornillo", "Sur"): (7, 0),
    }
    from models import Event
    with base.SessionTest() as db:
        event = db.query(Event).filter(Event.event_type == "inventory.imported").one()
        assert event.description == "Importación de existencias: 2 nueva(s) y 1 actualizada(s). 1 con diferencia: 1249 de más y 0 de menos"


def test_is_all_or_nothing_and_reports_each_bad_row():
    a = _company("Empresa A", "ib@example.com")
    r = client.post("/import/inventory", headers=a, json={"rows": [
        {"sku": "T-1", "warehouse": "Norte", "quantity": "10"},
        {"sku": "NO-EXISTE", "warehouse": "Norte", "quantity": "1"},
        {"sku": "T-2", "warehouse": "Oeste", "quantity": "1"},
        {"sku": "T-2", "warehouse": "Sur", "quantity": "-3"},
        {"sku": "T-2", "warehouse": "Sur", "quantity": "2,5"},
        {"sku": "T-1", "warehouse": "NORTE", "quantity": "4"},
        {"warehouse": "Sur", "quantity": "abc"},
        {"sku": "T-2", "warehouse": "Norte", "quantity": " "},
    ]})
    assert r.status_code == 422
    errors = {e["row"]: e["error"] for e in r.json()["detail"]["errors"]}
    assert set(errors) == {2, 3, 4, 5, 6, 7, 8}
    assert "NO-EXISTE no existe" in errors[2]
    assert "«Oeste» no existe" in errors[3]
    assert "negativo" in errors[4]
    assert "entero" in errors[5]
    assert "repetido en el archivo" in errors[6]
    assert "falta el SKU" in errors[7] and "no es un número" in errors[7]
    assert "faltan las existencias" in errors[8]
    assert _stock(a) == {}


def test_cannot_touch_another_companys_products_or_warehouses():
    a = _company("Empresa A", "ic@example.com")
    assert client.post("/import/inventory", headers=a, json={"rows": [
        {"sku": "T-1", "warehouse": "Norte", "quantity": 5},
    ]}).status_code == 200
    b = token("Empresa B", "id@example.com")
    r = client.post("/import/inventory", headers=b, json={"rows": [{"sku": "T-1", "warehouse": "Norte", "quantity": "9"}]})
    assert r.status_code == 422
    assert {e["row"] for e in r.json()["detail"]["errors"]} == {1}
    assert _stock(a) == {("Tornillo", "Norte"): (5, 0)}
    assert _stock(b) == {}


def test_blank_minimum_keeps_the_current_minimum():
    """Reimportar solo las existencias (columna Mínimo vacía) no borra los mínimos ya configurados."""
    a = _company("Empresa A", "ie@example.com")
    assert client.post("/import/inventory", headers=a, json={"rows": [
        {"sku": "T-1", "warehouse": "Norte", "quantity": "10", "minimum_quantity": "25"},
    ]}).status_code == 200
    r = client.post("/import/inventory", headers=a, json={"rows": [
        {"sku": "T-1", "warehouse": "Norte", "quantity": "3", "minimum_quantity": ""},
        {"sku": "T-2", "warehouse": "Sur", "quantity": "4"},  # sin columna Mínimo
    ]})
    assert r.status_code == 200, r.text
    assert (r.json()["imported"], r.json()["created"], r.json()["updated"]) == (2, 1, 1)
    assert _stock(a) == {("Tornillo", "Norte"): (3, 25), ("Tuerca", "Sur"): (4, 0)}


def test_rejects_ambiguous_warehouse():
    a = _company("Empresa A", "ambiguous@example.com")
    assert client.post("/import/warehouses", headers=a, json={"rows": [
        {"name": "norte"},
    ]}).status_code == 200
    r = client.post("/import/inventory", headers=a, json={"rows": [
        {"sku": "T-1", "warehouse": "Norte", "quantity": 5},
    ]})
    assert r.status_code == 422, r.text
    assert "varias bodegas" in r.json()["detail"]["errors"][0]["error"]
    assert _stock(a) == {}


def test_equal_skus_and_warehouse_names_are_isolated_by_company():
    a = _company("Empresa A", "same-a@example.com")
    b = _company("Empresa B", "same-b@example.com")
    for headers, quantity in ((a, 5), (b, 10), (b, 12)):
        r = client.post("/import/inventory", headers=headers, json={"rows": [
            {"sku": "T-1", "warehouse": "Norte", "quantity": quantity},
        ]})
        assert r.status_code == 200, r.text
    assert _stock(a) == {("Tornillo", "Norte"): (5, 0)}
    assert _stock(b) == {("Tornillo", "Norte"): (12, 0)}


def test_integrity_conflict_rolls_back(monkeypatch):
    from sqlalchemy.exc import IntegrityError
    from models import Event

    a = _company("Empresa A", "conflict@example.com")
    assert client.post("/inventory", headers=a, json={
        "product_id": 1, "warehouse_id": 1, "quantity": 3, "minimum_quantity": 2,
    }).status_code == 201

    def fail_commit(session):
        # Fuerza la escritura provisional de filas y evento antes del error.
        session.flush()
        raise IntegrityError("simulated conflict", {}, Exception("test conflict"))

    with monkeypatch.context() as patch:
        patch.setattr(base.SessionTest.class_, "commit", fail_commit)
        r = client.post("/import/inventory", headers=a, json={"rows": [
            {"sku": "T-1", "warehouse": "Norte", "quantity": 99, "minimum_quantity": 8},
            {"sku": "T-2", "warehouse": "Sur", "quantity": 7},
        ]})

    assert r.status_code == 409, r.text
    assert r.json() == {"detail": "No se pudieron guardar las existencias por un conflicto de integridad."}
    assert _stock(a) == {("Tornillo", "Norte"): (3, 2)}
    with base.SessionTest() as db:
        assert db.query(Event).filter(Event.event_type == "inventory.imported").count() == 0


def test_reports_only_the_rows_whose_quantity_changed():
    a = _company("Empresa A", "dif@example.com")
    rows = [
        {"sku": "T-1", "warehouse": "Norte", "quantity": "10", "minimum_quantity": "2"},
        {"sku": "T-1", "warehouse": "Sur", "quantity": "5"},
        {"sku": "T-2", "warehouse": "Sur", "quantity": "8"},
    ]
    # Carga inicial: todo es nuevo, no hay nada contra qué comparar.
    first = client.post("/import/inventory", headers=a, json={"rows": rows})
    assert first.status_code == 200 and first.json()["differences"] == []

    rows[0]["minimum_quantity"] = "4"  # cambiar solo el mínimo no es una diferencia de conteo
    rows[1]["quantity"], rows[2]["quantity"] = "2", "9"
    r = client.post("/import/inventory", headers=a, json={"rows": rows})
    assert r.status_code == 200, r.text
    assert r.json()["updated"] == 3
    assert [(d["sku"], d["warehouse_name"], d["previous"], d["quantity"], d["difference"]) for d in r.json()["differences"]] == [
        ("T-1", "Sur", 5, 2, -3), ("T-2", "Sur", 8, 9, 1),
    ]
    from models import Event
    with base.SessionTest() as db:
        last = db.query(Event).filter(Event.event_type == "inventory.imported").order_by(Event.id.desc()).first()
        assert last.description.endswith("2 con diferencia: 1 de más y 3 de menos")

    # Reimportar el mismo archivo ya no produce diferencias.
    assert client.post("/import/inventory", headers=a, json={"rows": rows}).json()["differences"] == []


def test_stale_count_sheet_does_not_overwrite_later_changes():
    a = _company("Empresa A", "stale@example.com")

    def send(*rows):
        return client.post("/import/inventory", headers=a, json={"rows": [
            {"sku": sku, "warehouse": "Norte", "system_quantity": system, "quantity": quantity} for sku, system, quantity in rows
        ]})

    assert send(("T-1", "", "10"), ("T-2", "0", "5")).status_code == 200  # nuevas: vacío o 0 no es conflicto
    # Hoja exportada con 10 y 5; después alguien deja T-1 en 8.
    assert client.post("/inventory", headers=a, json={
        "product_id": 1, "warehouse_id": 1, "quantity": 8, "minimum_quantity": 0,
    }).status_code == 201
    r = send(("T-1", "10", "10"), ("T-2", "5", "4"))
    assert r.status_code == 409, r.text
    detail = r.json()["detail"]
    assert detail["stale"] is True
    assert detail["errors"] == [{"row": 1, "error": "T-1 en «Norte»: la hoja partía de 10, ahora hay 8 y contaste 10"}]
    assert _stock(a) == {("Tornillo", "Norte"): (8, 0), ("Tuerca", "Norte"): (5, 0)}  # todo o nada

    # Hoja al día: se importa. Repetir el mismo archivo tampoco es un conflicto.
    for _ in range(2):
        assert send(("T-1", "8", "7"), ("T-2", "5", "4")).status_code == 200
    assert _stock(a) == {("Tornillo", "Norte"): (7, 0), ("Tuerca", "Norte"): (4, 0)}
    # Sin «En sistema» se conserva el comportamiento anterior.
    assert send(("T-1", None, "20")).status_code == 200
    assert send(("T-1", "x", "20")).status_code == 422
