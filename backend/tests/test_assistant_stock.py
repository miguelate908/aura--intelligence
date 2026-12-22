"""Asistente: «¿qué debo reponer?» responde con las existencias en el mínimo o por debajo, solo de la empresa con sesión."""
import os

os.environ["DATABASE_URL"] = "sqlite://"

import test_inventory as inv
from test_inventory import client, _company

setup_function = inv.setup_function
teardown_function = inv.teardown_function


def _ask(headers, message):
    response = client.post("/assistant/chat", headers=headers, json={"message": message})
    assert response.status_code == 200, response.text
    return response.json()


def _stock(headers, product, warehouse, quantity, minimum):
    payload = {"product_id": product, "warehouse_id": warehouse, "quantity": quantity, "minimum_quantity": minimum}
    assert client.post("/inventory", headers=headers, json=payload).status_code == 201


def test_without_inventory_explains_how_to_start():
    a, _, _ = _company("Empresa A", "stock-a1@example.com", "A1")
    answer = _ask(a, "¿Qué productos debo reponer?")
    assert answer["intent"] == "stock"
    assert "Todavía no has registrado existencias" in answer["reply"]


def test_lists_only_items_at_or_below_minimum_sold_out_first():
    a, p1, w = _company("Empresa A", "stock-a2@example.com", "A1")
    p2 = client.post("/products/", headers=a, json={"company_id": 1, "sku": "A2", "name": "Producto A2", "price": 1}).json()["id"]
    p3 = client.post("/products/", headers=a, json={"company_id": 1, "sku": "A3", "name": "Producto A3", "price": 1}).json()["id"]
    _stock(a, p1, w, 2, 30)  # faltan 28
    _stock(a, p2, w, 0, 10)  # agotado, faltan 10: va primero aunque falten menos
    _stock(a, p3, w, 50, 5)  # disponible

    answer = _ask(a, "productos con stock bajo")
    reply = answer["reply"]
    assert answer["intent"] == "stock"
    assert "2 de 3 existencia(s)" in reply
    assert "Producto A2 (SKU A2) en Bodega Empresa A: agotado (mínimo 10; faltan 10 para el mínimo)" in reply
    assert "Producto A1 (SKU A1) en Bodega Empresa A: quedan 2 (mínimo 30; faltan 28 para el mínimo)" in reply
    assert reply.index("Producto A2") < reply.index("Producto A1")
    assert "Producto A3" not in reply


def test_all_available_says_so():
    a, p, w = _company("Empresa A", "stock-a3@example.com", "A1")
    _stock(a, p, w, 8, 3)
    answer = _ask(a, "¿Cómo está mi inventario?")
    assert answer["intent"] == "stock"
    assert "Ninguna de tus 1 existencia(s)" in answer["reply"]


def test_each_company_only_sees_its_own_stock():
    a, pa, wa = _company("Empresa A", "stock-a4@example.com", "A1")
    b, pb, wb = _company("Empresa B", "stock-b4@example.com", "B1", company_id=2)
    _stock(a, pa, wa, 0, 5)

    reply_b = _ask(b, "qué debo reponer")["reply"]
    assert "Producto A1" not in reply_b
    assert "Todavía no has registrado existencias" in reply_b

    _stock(b, pb, wb, 1, 7)
    reply_a = _ask(a, "qué debo reponer")["reply"]
    reply_b = _ask(b, "qué debo reponer")["reply"]
    assert "SKU A1" in reply_a and "SKU B1" not in reply_a
    assert "SKU B1" in reply_b and "SKU A1" not in reply_b
    assert "Bodega Empresa B" not in reply_a
    assert "Bodega Empresa A" not in reply_b


def test_other_intents_keep_their_routing():
    a, _, _ = _company("Empresa A", "stock-a5@example.com", "A1")
    assert _ask(a, "¿Qué bodegas tengo?")["intent"] == "warehouses"
    assert _ask(a, "bodegas del inventario")["intent"] == "warehouses"
    assert _ask(a, "productos con precio mayor a 100")["intent"] == "products"
    assert _ask(a, "revisa la calidad de mis datos")["intent"] == "quality"
    assert "reponer" in _ask(a, "ayuda")["reply"]


def test_sku_distinguishes_products_with_the_same_name():
    a, p1, w = _company("Empresa A", "stock-sku@example.com", "A1")
    product = client.post("/products/", headers=a, json={
        "company_id": 1, "sku": "A2", "name": "Producto A1", "price": 1,
    })
    assert product.status_code == 200, product.text
    _stock(a, p1, w, 0, 5)
    _stock(a, product.json()["id"], w, 2, 4)

    answer = _ask(a, "¿Qué debo reponer?")
    assert answer["intent"] == "stock"
    assert "Producto A1 (SKU A1) en Bodega Empresa A: agotado" in answer["reply"]
    assert "Producto A1 (SKU A2) en Bodega Empresa A: quedan 2" in answer["reply"]
