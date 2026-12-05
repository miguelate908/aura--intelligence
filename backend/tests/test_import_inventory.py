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
        {"sku": "T-1", "warehouse": "Sur", "quantity": "", "minimum_quantity": ""},  # vacío = 0
    ]})
    assert r.status_code == 200, r.text
    assert r.json() == {"imported": 3, "created": 2, "updated": 1}
    assert _stock(a) == {
        ("Tornillo", "Norte"): (1250, 100),
        ("Tuerca", "Sur"): (0, 5),
        ("Tornillo", "Sur"): (0, 0),
    }
    from models import Event
    with base.SessionTest() as db:
        event = db.query(Event).filter(Event.event_type == "inventory.imported").one()
        assert event.description == "Importación de existencias: 2 nueva(s) y 1 actualizada(s)"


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
    ]})
    assert r.status_code == 422
    errors = {e["row"]: e["error"] for e in r.json()["detail"]["errors"]}
    assert set(errors) == {2, 3, 4, 5, 6, 7}
    assert "NO-EXISTE no existe" in errors[2]
    assert "«Oeste» no existe" in errors[3]
    assert "negativo" in errors[4]
    assert "entero" in errors[5]
    assert "repetido en el archivo" in errors[6]
    assert "falta el SKU" in errors[7] and "no es un número" in errors[7]
    assert _stock(a) == {}


def test_cannot_touch_another_companys_products_or_warehouses():
    _company("Empresa A", "ic@example.com")
    b = token("Empresa B", "id@example.com")
    r = client.post("/import/inventory", headers=b, json={"rows": [{"sku": "T-1", "warehouse": "Norte", "quantity": "9"}]})
    assert r.status_code == 422
    assert {e["row"] for e in r.json()["detail"]["errors"]} == {1}
