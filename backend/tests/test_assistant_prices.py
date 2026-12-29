"""Asistente: los importes se leen y se muestran como en Colombia («100.000» es cien mil, no cien)."""
import os

os.environ["DATABASE_URL"] = "sqlite://"

import pytest

import test_inventory as inv
from routers.assistant import _amount, _money
from test_inventory import client, _company

setup_function = inv.setup_function
teardown_function = inv.teardown_function


def _ask(headers, message):
    response = client.post("/assistant/chat", headers=headers, json={"message": message})
    assert response.status_code == 200, response.text
    return response.json()["reply"]


@pytest.mark.parametrize("text, expected", [
    ("mas de 100.000", 100_000),
    ("mas de $100.000.", 100_000),
    ("mas de 100,000", 100_000),
    ("mas de 1.250.000,50", 1_250_000.5),
    ("mas de 10000", 10_000),
    ("mas de 99,5", 99.5),
    ("mas de 99.5", 99.5),
    ("mas de 100 mil", 100_000),
    ("mas de 1,5 millones", 1_500_000),
    ("mas de 1 millon", 1_000_000),
    ("mas de 2 mil millones", 2_000_000_000),
    ("mas de 5 milimetros", 5),
    ("mas de 1.2.3", None),
    ("mas caros", None),
])
def test_amount(text, expected):
    assert _amount(text)[0] == expected


def test_money_uses_colombian_format():
    assert [_money(v) for v in (18500, 1234567.5, 0, None)] == ["18.500", "1.234.567,50", "0", "0"]


@pytest.mark.parametrize("written", ["100.000", "$ 100.000", "100000", "100 mil"])
def test_price_filter_understands_thousands(written):
    a, _, _ = _company("Empresa A", "precios-a@example.com", "A1")
    for sku, name, price in (("T1", "Tornillo", 18500), ("T2", "Taladro", 289000)):
        created = client.post("/products/", headers=a, json={"company_id": 1, "sku": sku, "name": name, "price": price})
        assert created.status_code == 200, created.text

    reply = _ask(a, f"productos de más de {written}")
    assert "mayor a 100.000:" in reply
    assert "Taladro (SKU T2) · 289.000" in reply
    assert "Tornillo" not in reply

    reply = _ask(a, f"productos con precio menor a {written}")
    assert "Tornillo (SKU T1) · 18.500" in reply
    assert "Taladro" not in reply


def test_ambiguous_amount_asks_instead_of_guessing():
    a, _, _ = _company("Empresa A", "precios-b@example.com", "A1")
    assert "No entendí el valor «1.2.3»" in _ask(a, "productos de más de 1.2.3")
