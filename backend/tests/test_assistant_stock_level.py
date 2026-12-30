"""Asistente: «¿cuánto hay de X?» responde con las existencias por bodega, solo de la empresa con sesión."""
import os

os.environ["DATABASE_URL"] = "sqlite://"

import pytest

import test_inventory as inv
from test_assistant_stock import _ask, _stock
from test_inventory import client, _company

setup_function = inv.setup_function
teardown_function = inv.teardown_function


def _product(headers, sku, name, cid=1):
    r = client.post("/products/", headers=headers, json={"company_id": cid, "sku": sku, "name": name, "price": 1})
    assert r.status_code == 200, r.text
    return r.json()["id"]


def _warehouse(headers, name, cid=1):
    r = client.post("/warehouses/", headers=headers, json={"company_id": cid, "name": name})
    assert r.status_code == 200, r.text
    return r.json()["id"]


def _setup():
    a, _, w1 = _company("Empresa A", "nivel-a@example.com", "A1")
    w2 = _warehouse(a, "Bodega Sur")
    small, big = _product(a, "ARR-500", "Arroz premium 500 g"), _product(a, "ARR-5K", "Arroz premium 5 kg")
    _product(a, "TOR-001", "Tornillo drywall 6x1 (caja x100)")
    _stock(a, small, w1, 1250, 0)
    _stock(a, small, w2, 40, 0)
    _stock(a, big, w2, 7, 0)
    return a


SMALL = "Arroz premium 500 g (SKU ARR-500): 1.290 en total (Bodega Empresa A: 1.250 · Bodega Sur: 40)"
BIG = "Arroz premium 5 kg (SKU ARR-5K): 7 en Bodega Sur"


@pytest.mark.parametrize("question, present, absent", [
    ("¿Cuánto hay de arroz?", [SMALL, BIG], ["Tornillo"]),
    ("¿Cuántas unidades tengo de ARR-500?", [SMALL], [BIG]),
    ("stock de arr 500", [SMALL], [BIG]),
    ("existencias de arroz 5kg", [BIG], [SMALL]),
    ("¿Cuánto arroz queda en la Bodega Sur?", ["(SKU ARR-500): 40 en Bodega Sur", BIG], ["1.250"]),
    ("¿Cuántos tornillos hay?", ["(SKU TOR-001): sin existencias registradas"], ["Arroz"]),
    ("¿Cuánto hay de cemento?", ["No encontré productos que coincidan con «cemento»"], ["Arroz"]),
])
def test_stock_level_questions(question, present, absent):
    answer = _ask(_setup(), question)
    assert answer["intent"] == "stock_level", answer
    for text in present:
        assert text in answer["reply"]
    for text in absent:
        assert text not in answer["reply"]


@pytest.mark.parametrize("question, intent", [
    ("¿Cuántos clientes tengo?", "customers"),
    ("¿Cuántos clientes hay?", "customers"),
    ("¿Cuántos productos tengo?", "products"),
    ("¿Cuántos productos hay?", "products"),
    ("¿Cuántas bodegas tengo?", "warehouses"),
    ("¿Cuántas bodegas hay?", "warehouses"),
    ("¿Cuánto inventario tengo?", "stock"),
    ("stock de productos agotados", "stock"),
    ("inventario de la bodega sur", "warehouses"),
    ("¿Cuántos usuarios tengo?", "fallback"),
    ("¿Cuántos eventos hay?", "events"),
    ("¿Cuántos productos valen más de 100 mil?", "products"),
])
def test_other_questions_keep_their_answer(question, intent):
    assert _ask(_setup(), question)["intent"] == intent


def test_other_company_stock_is_never_shown():
    _setup()
    b, _, _ = _company("Empresa B", "nivel-b@example.com", "B1", company_id=2)
    reply = _ask(b, "¿Cuánto hay de arroz en Bodega Sur?")["reply"]
    assert "No encontré productos" in reply
    assert "ARR" not in reply


def test_search_finds_products_by_sku():
    reply = _ask(_setup(), "busca TOR-001")["reply"]
    assert "Tornillo drywall 6x1 (caja x100) (SKU TOR-001)" in reply
