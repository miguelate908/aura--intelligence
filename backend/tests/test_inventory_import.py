"""Importación masiva de existencias por SKU y bodega: todo o nada, solo en la empresa con sesión."""
import os

os.environ["DATABASE_URL"] = "sqlite://"

import test_auth_tenant_isolation as base
from test_auth_tenant_isolation import client, register
from routers import inventory

if not any(getattr(r, "path", "").startswith("/inventory") for r in base.app.routes):
    base.app.include_router(inventory.router)


def setup_function():
    os.environ["DISABLE_RATE_LIMIT"] = "1"
    base.setup_function()


def teardown_function():
    os.environ.pop("DISABLE_RATE_LIMIT", None)


def _company(name: str, email: str, company_id: int = 1):
    headers = {"Authorization": f"Bearer {register(name, email)}"}
    for sku in ("TOR-001", "PIN-020"):
        r = client.post("/products/", headers=headers, json={"company_id": company_id, "sku": sku, "name": f"Producto {sku}", "price": 1})
        assert r.status_code == 200, r.text
    for wh in ("Bodega Principal", "Bodega Norte"):
        r = client.post("/warehouses/", headers=headers, json={"company_id": company_id, "name": wh})
        assert r.status_code == 200, r.text
    return headers


def test_import_requires_session():
    assert client.post("/inventory/import", json={"rows": [{"sku": "X"}]}).status_code == 401


def test_import_creates_then_updates_by_sku_and_warehouse():
    a = _company("Empresa A", "imp-a@example.com")
    rows = [
        {"sku": "TOR-001", "warehouse": "Bodega Principal", "quantity": "0", "minimum_quantity": "2"},
        {"sku": " tor-001 ", "warehouse": "bodega norte", "quantity": "1.200", "minimum_quantity": ""},
        {"sku": "PIN-020", "warehouse": "Bodega Norte", "quantity": 3, "minimum_quantity": 5},
    ]
    r = client.post("/inventory/import", headers=a, json={"rows": rows})
    assert r.status_code == 200, r.text
    assert r.json() == {"imported": 3, "created": 3, "updated": 0}

    stock = {(s["product_name"], s["warehouse_name"]): (s["quantity"], s["minimum_quantity"]) for s in client.get("/inventory", headers=a).json()}
    assert stock == {
        ("Producto TOR-001", "Bodega Principal"): (0, 2),
        ("Producto TOR-001", "Bodega Norte"): (1200, 0),
        ("Producto PIN-020", "Bodega Norte"): (3, 5),
    }

    again = client.post("/inventory/import", headers=a, json={"rows": [{"sku": "TOR-001", "warehouse": "Bodega Principal", "quantity": "8", "minimum_quantity": "2"}]})
    assert again.json() == {"imported": 1, "created": 0, "updated": 1}
    assert len(client.get("/inventory", headers=a).json()) == 3

    events = client.get("/events/", headers=a).json()
    imported = [e for e in events if e["event_type"] == "inventory.imported"]
    assert len(imported) == 2
    assert any("3 registrada(s), 0 actualizada(s)" in e["description"] for e in imported)


def test_one_bad_row_rejects_the_whole_file():
    a = _company("Empresa A", "imp-b@example.com")
    rows = [
        {"sku": "TOR-001", "warehouse": "Bodega Principal", "quantity": "5"},
        {"sku": "NO-EXISTE", "warehouse": "Bodega Principal", "quantity": "5"},
        {"sku": "PIN-020", "warehouse": "Bodega Sur", "quantity": "5"},
        {"sku": "PIN-020", "warehouse": "Bodega Norte", "quantity": "-1"},
        {"sku": "PIN-020", "warehouse": "Bodega Norte", "quantity": "2,5"},
        {"sku": "TOR-001", "warehouse": "Bodega Principal", "quantity": "7"},
        {"sku": "", "warehouse": "", "quantity": ""},
    ]
    r = client.post("/inventory/import", headers=a, json={"rows": rows})
    assert r.status_code == 422, r.text
    errors = {e["row"]: e["error"] for e in r.json()["detail"]["errors"]}
    assert set(errors) == {2, 3, 4, 5, 6, 7}
    assert "SKU NO-EXISTE" in errors[2]
    assert "Bodega Sur" in errors[3]
    assert "Existencias" in errors[4] and "Existencias" in errors[5]
    assert "repetido en el archivo" in errors[6]
    assert "SKU: es obligatorio" in errors[7] and "Bodega: es obligatoria" in errors[7] and "Existencias: es obligatorio" in errors[7]
    assert client.get("/inventory", headers=a).json() == []


def test_cannot_import_into_another_company():
    a = _company("Empresa A", "imp-c@example.com")
    b = {"Authorization": f"Bearer {register('Empresa B', 'imp-d@example.com')}"}
    row = {"sku": "TOR-001", "warehouse": "Bodega Principal", "quantity": "5"}
    r = client.post("/inventory/import", headers=b, json={"rows": [row]})
    assert r.status_code == 422
    assert client.get("/inventory", headers=a).json() == []
    assert client.get("/inventory", headers=b).json() == []


def test_ambiguous_warehouse_name_is_rejected():
    a = _company("Empresa A", "imp-e@example.com")
    assert client.post("/warehouses/", headers=a, json={"company_id": 1, "name": "bodega norte"}).status_code == 200
    r = client.post("/inventory/import", headers=a, json={"rows": [{"sku": "TOR-001", "warehouse": "Bodega Norte", "quantity": "1"}]})
    assert r.status_code == 422
    assert "Hay 2 bodegas" in r.json()["detail"]["errors"][0]["error"]
