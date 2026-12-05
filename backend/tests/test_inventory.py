"""Inventario: existencias por producto y bodega, solo de la empresa con sesión."""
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


def _company(name: str, email: str, sku: str, company_id: int = 1):
    headers = {"Authorization": f"Bearer {register(name, email)}"}
    product = client.post("/products/", headers=headers, json={"company_id": company_id, "sku": sku, "name": f"Producto {sku}", "price": 1})
    warehouse = client.post("/warehouses/", headers=headers, json={"company_id": company_id, "name": f"Bodega {name}"})
    assert product.status_code == 200 and warehouse.status_code == 200
    return headers, product.json()["id"], warehouse.json()["id"]


def test_inventory_requires_session():
    assert client.get("/inventory").status_code == 401
    assert client.post("/inventory", json={"product_id": 1, "warehouse_id": 1}).status_code == 401


def test_save_creates_then_updates_without_duplicates():
    a, product, warehouse = _company("Empresa A", "inv-a@example.com", "A1")

    first = client.post("/inventory", headers=a, json={"product_id": product, "warehouse_id": warehouse, "quantity": 10, "minimum_quantity": 3})
    assert first.status_code == 201, first.text
    assert first.json()["created"] is True

    second = client.post("/inventory", headers=a, json={"product_id": product, "warehouse_id": warehouse, "quantity": 2, "minimum_quantity": 3})
    assert second.status_code == 201, second.text
    assert second.json()["created"] is False
    assert second.json()["id"] == first.json()["id"]

    rows = client.get("/inventory", headers=a).json()
    assert len(rows) == 1
    assert rows[0]["quantity"] == 2 and rows[0]["minimum_quantity"] == 3
    assert rows[0]["product_name"] == "Producto A1" and rows[0]["warehouse_name"] == "Bodega Empresa A"


def test_each_company_sees_and_writes_only_its_own_inventory():
    a, product_a, warehouse_a = _company("Empresa A", "inv-a2@example.com", "A1")
    b, product_b, warehouse_b = _company("Empresa B", "inv-b2@example.com", "B1", company_id=2)
    assert client.post("/inventory", headers=a, json={"product_id": product_a, "warehouse_id": warehouse_a, "quantity": 5}).status_code == 201

    assert client.get("/inventory", headers=b).json() == []

    # B no puede usar el producto ni la bodega de A, ni mezclarlos con los suyos.
    for payload in (
        {"product_id": product_a, "warehouse_id": warehouse_a},
        {"product_id": product_a, "warehouse_id": warehouse_b},
        {"product_id": product_b, "warehouse_id": warehouse_a},
    ):
        response = client.post("/inventory", headers=b, json={**payload, "quantity": 99})
        assert response.status_code == 404, payload

    rows_a = client.get("/inventory", headers=a).json()
    assert len(rows_a) == 1 and rows_a[0]["quantity"] == 5


def test_rejects_negative_quantities_and_invalid_ids():
    a, product, warehouse = _company("Empresa A", "inv-a3@example.com", "A1")
    for payload in (
        {"product_id": product, "warehouse_id": warehouse, "quantity": -1},
        {"product_id": product, "warehouse_id": warehouse, "minimum_quantity": -1},
        {"product_id": 0, "warehouse_id": warehouse},
        {"product_id": product, "warehouse_id": 0},
    ):
        assert client.post("/inventory", headers=a, json=payload).status_code == 422, payload
    assert client.get("/inventory", headers=a).json() == []


def _inventory_events(headers):
    return [e for e in client.get("/events/", headers=headers).json() if e["entity_type"] == "inventory"]


def test_saving_inventory_records_an_event_for_the_company():
    a, product, warehouse = _company("Empresa A", "inv-a4@example.com", "A1")
    b, _, _ = _company("Empresa B", "inv-b4@example.com", "B1", company_id=2)

    first = client.post("/inventory", headers=a, json={"product_id": product, "warehouse_id": warehouse, "quantity": 10, "minimum_quantity": 3}).json()
    client.post("/inventory", headers=a, json={"product_id": product, "warehouse_id": warehouse, "quantity": 2, "minimum_quantity": 3})

    events = {e["event_type"]: e for e in _inventory_events(a)}
    assert set(events) == {"inventory.created", "inventory.updated"}
    assert events["inventory.created"]["description"] == "Existencias de «Producto A1» en «Bodega Empresa A» registradas: 10 (mínimo 3)"
    assert events["inventory.updated"]["description"] == "Existencias de «Producto A1» en «Bodega Empresa A» actualizadas: 2 (mínimo 3)"
    assert all(e["entity_id"] == first["id"] for e in events.values())

    assert _inventory_events(b) == []


def test_rejected_saves_record_no_event():
    a, product, warehouse = _company("Empresa A", "inv-a5@example.com", "A1")
    b, product_b, _ = _company("Empresa B", "inv-b5@example.com", "B1", company_id=2)

    assert client.post("/inventory", headers=a, json={"product_id": product, "warehouse_id": warehouse, "quantity": -1}).status_code == 422
    assert client.post("/inventory", headers=a, json={"product_id": product_b, "warehouse_id": warehouse}).status_code == 404

    assert _inventory_events(a) == []
    assert _inventory_events(b) == []


def test_assistant_answers_low_stock_only_with_own_company_data():
    from routers import assistant
    if not any(getattr(r, "path", "") == "/assistant/chat" for r in base.app.routes):
        base.app.include_router(assistant.router)
    a, product_a, warehouse_a = _company("Empresa A", "inv-chat-a@example.com", "A1")
    b, product_b, warehouse_b = _company("Empresa B", "inv-chat-b@example.com", "B1", company_id=2)

    def ask(headers, message):
        response = client.post("/assistant/chat", headers=headers, json={"message": message})
        assert response.status_code == 200, response.text
        return response.json()

    empty = ask(a, "¿Qué productos tienen stock bajo?")
    assert empty["intent"] == "inventory" and "Todavía no tienes existencias" in empty["reply"]

    second = client.post("/products/", headers=a, json={"company_id": 1, "sku": "A2", "name": "Producto A2", "price": 1}).json()["id"]
    for product, quantity, minimum in ((product_a, 0, 3), (second, 10, 3)):
        saved = client.post("/inventory", headers=a, json={"product_id": product, "warehouse_id": warehouse_a, "quantity": quantity, "minimum_quantity": minimum})
        assert saved.status_code == 201, saved.text
    assert client.post("/inventory", headers=b, json={"product_id": product_b, "warehouse_id": warehouse_b, "quantity": 1, "minimum_quantity": 9}).status_code == 201

    low = ask(a, "¿Qué productos tienen stock bajo?")
    assert low["intent"] == "inventory"
    assert "Producto A1 en Bodega Empresa A: 0 (mínimo 3) · agotado" in low["reply"]
    assert "(1 de 2)" in low["reply"]
    assert "A2" not in low["reply"] and "Empresa B" not in low["reply"]

    overview = ask(a, "Estado del inventario")
    assert overview["intent"] == "inventory"
    assert "10 unidad(es) en 2 registro(s)" in overview["reply"] and "stock bajo (en su mínimo o por debajo): 1" in overview["reply"]

    # La regla es la del panel: cantidad igual al mínimo también es stock bajo.
    client.post("/inventory", headers=a, json={"product_id": product_a, "warehouse_id": warehouse_a, "quantity": 3, "minimum_quantity": 3})
    assert "Producto A1 en Bodega Empresa A: 3 (mínimo 3)" in ask(a, "productos por reponer")["reply"]
    client.post("/inventory", headers=a, json={"product_id": product_a, "warehouse_id": warehouse_a, "quantity": 4, "minimum_quantity": 3})
    assert "Ninguna de tus 2 existencia(s)" in ask(a, "¿hay algo agotado?")["reply"]

    # «bodega» sigue respondiendo con bodegas.
    assert ask(a, "¿Qué bodegas tengo?")["intent"] == "warehouses"
