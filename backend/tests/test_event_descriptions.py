"""Las descripciones de eventos que ve el cliente están en español y concuerdan en género."""
import os

os.environ["DATABASE_URL"] = "sqlite://"

import pytest

import test_auth_tenant_isolation as base
from test_auth_tenant_isolation import client, register
from services.events import describe_record_event

CASES = [
    ("/customers/", {"name": "Ana Pérez"}, {"name": "Ana P."}, "Cliente", "o"),
    ("/products/", {"sku": "T-1", "name": "Tornillo", "price": 100}, {"sku": "T-1", "name": "Tornillo 2", "price": 120}, "Producto", "o"),
    ("/warehouses/", {"name": "Norte"}, {"name": "Norte 2", "location": "Bello"}, "Bodega", "a"),
]


def setup_function():
    os.environ["DISABLE_RATE_LIMIT"] = "1"
    base.setup_function()


def teardown_function():
    os.environ.pop("DISABLE_RATE_LIMIT", None)


@pytest.mark.parametrize("path,create,update,label,ending", CASES)
def test_create_update_delete_events_are_described_in_spanish(path, create, update, label, ending):
    headers = {"Authorization": f"Bearer {register('Empresa ES', 'eventos-es@example.com')}"}
    rid = client.post(path, headers=headers, json={"company_id": 1, **create}).json()["id"]
    assert client.put(f"{path}{rid}", headers=headers, json=update).status_code == 200
    assert client.delete(f"{path}{rid}", headers=headers).status_code == 204

    descriptions = {e["description"] for e in client.get("/events/", headers=headers).json()}
    assert f"{label} «{create['name']}» cread{ending}" in descriptions
    assert f"{label} «{update['name']}» actualizad{ending}" in descriptions
    assert f"{label} «{update['name']}» eliminad{ending}" in descriptions
    assert not any(d and d.endswith(("created", "updated", "deleted")) for d in descriptions)


def test_unknown_entity_falls_back_to_capitalized_type():
    assert describe_record_event("supplier", "ACME", "created") == "Supplier «ACME» creado"
