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


def _ask(headers, message):
    response = client.post("/assistant/chat", headers=headers, json={"message": message})
    assert response.status_code == 200, response.text
    return response.json()


def test_assistant_lists_stock_to_reorder_only_for_own_company():
    a, product_a, warehouse_a = _company("Empresa A", "stock-a@example.com", "A1")
    b, product_b, warehouse_b = _company("Empresa B", "stock-b@example.com", "B1", company_id=2)
    second = client.post("/products/", headers=a, json={"company_id": 1, "sku": "A2", "name": "Producto A2", "price": 1})
    third = client.post("/products/", headers=a, json={"company_id": 1, "sku": "A3", "name": "Producto A3", "price": 1})
    assert second.status_code == 200 and third.status_code == 200
    for payload in (
        {"product_id": product_a, "warehouse_id": warehouse_a, "quantity": 2, "minimum_quantity": 5},  # bajo mínimo
        {"product_id": second.json()["id"], "warehouse_id": warehouse_a, "quantity": 0, "minimum_quantity": 0},  # agotado
        {"product_id": third.json()["id"], "warehouse_id": warehouse_a, "quantity": 50, "minimum_quantity": 5},  # suficiente
    ):
        assert client.post("/inventory", headers=a, json=payload).status_code == 201
    assert client.post("/inventory", headers=b, json={"product_id": product_b, "warehouse_id": warehouse_b, "quantity": 1, "minimum_quantity": 10}).status_code == 201

    reply_a = _ask(a, "¿Qué productos debo reponer?")
    assert reply_a["intent"] == "stock"
    text = reply_a["reply"]
    assert "Por reponer: 2 de 3 registro(s)" in text and "1 agotado(s)" in text
    assert "Producto A1 (SKU A1) en Bodega Empresa A: 2 (mínimo 5)" in text
    assert "Producto A2 (SKU A2) en Bodega Empresa A: 0 (mínimo 0) · agotado" in text
    # Primero los agotados, aunque a otro le falten más unidades para su mínimo.
    assert text.index("Producto A2") < text.index("Producto A1")
    assert "Producto A3" not in text
    assert "B1" not in text and "Empresa B" not in text

    reply_b = _ask(b, "stock bajo")
    assert reply_b["intent"] == "stock"
    assert "Producto B1" in reply_b["reply"] and "Producto A" not in reply_b["reply"]


def test_assistant_stock_without_records_or_without_shortages():
    a, product, warehouse = _company("Empresa A", "stock-c@example.com", "A1")
    empty = _ask(a, "¿Cómo está mi inventario?")
    assert empty["intent"] == "stock"
    assert "Todavía no has registrado existencias" in empty["reply"]

    assert client.post("/inventory", headers=a, json={"product_id": product, "warehouse_id": warehouse, "quantity": 9, "minimum_quantity": 3}).status_code == 201
    ok = _ask(a, "existencias agotadas")
    assert ok["intent"] == "stock"
    assert "Ningún producto está por debajo de su mínimo (1 registro(s)" in ok["reply"]

    # Las preguntas sobre bodegas siguen yendo a la lista de bodegas.
    assert _ask(a, "¿Qué bodegas tengo?")["intent"] == "warehouses"
