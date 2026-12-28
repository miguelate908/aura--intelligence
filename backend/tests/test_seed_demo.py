"""La empresa de demostración trae existencias y se puede recrear sin dejar datos sueltos."""
import os

os.environ["DATABASE_URL"] = "sqlite://"

import test_auth_tenant_isolation as base
from models import Inventory, User
from routers.assistant import _stock
from scripts import seed_demo


def setup_function():
    base.setup_function()


def test_seed_includes_stock_and_can_be_run_again(monkeypatch):
    monkeypatch.setattr(seed_demo, "SessionLocal", base.TestingSessionLocal)
    monkeypatch.setattr(seed_demo, "engine", base.engine)
    monkeypatch.setattr("sys.argv", ["seed_demo.py", "--email", "demo@example.com"])

    for _ in range(2):  # la segunda vez borra y recrea la empresa
        seed_demo.main()
        with base.TestingSessionLocal() as db:
            assert db.query(Inventory).count() == len(seed_demo.PRODUCTS)
            reply = _stock(db, db.query(User).one().company_id)
            assert f"({len(seed_demo.LOW_STOCK)} de {len(seed_demo.PRODUCTS)} " in reply
            assert "Café molido 500 g" in reply
