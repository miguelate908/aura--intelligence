from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from core.security import get_current_user
from database import get_db
from models import Inventory, Product, User, Warehouse
from schemas import InventoryCreate
from services.events import create_event, describe_inventory_event


router = APIRouter(
    prefix="/inventory",
    tags=["Inventory"],
    dependencies=[Depends(get_current_user)],
)


def _company_product(db: Session, product_id: int, company_id: int) -> Product | None:
    return db.query(Product).filter(Product.id == product_id, Product.company_id == company_id).first()


def _company_warehouse(db: Session, warehouse_id: int, company_id: int) -> Warehouse | None:
    return db.query(Warehouse).filter(Warehouse.id == warehouse_id, Warehouse.company_id == company_id).first()


@router.get("")
def list_inventory(db: Session = Depends(get_db), user: User = Depends(get_current_user)):
    rows = (
        db.query(Inventory, Product.name, Warehouse.name)
        .join(Product, Product.id == Inventory.product_id)
        .join(Warehouse, Warehouse.id == Inventory.warehouse_id)
        .filter(Product.company_id == user.company_id, Warehouse.company_id == user.company_id)
        .order_by(Product.name, Warehouse.name)
        .all()
    )
    return [
        {
            "id": item.id,
            "product_id": item.product_id,
            "product_name": product_name,
            "warehouse_id": item.warehouse_id,
            "warehouse_name": warehouse_name,
            "quantity": item.quantity,
            "minimum_quantity": item.minimum_quantity,
        }
        for item, product_name, warehouse_name in rows
    ]


@router.post("", status_code=201)
def save_inventory(
    payload: InventoryCreate,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    product = _company_product(db, payload.product_id, user.company_id)
    warehouse = _company_warehouse(db, payload.warehouse_id, user.company_id)
    if product is None or warehouse is None:
        raise HTTPException(status_code=404, detail="Producto o bodega no encontrados en tu empresa")

    item = (
        db.query(Inventory)
        .filter(Inventory.product_id == product.id, Inventory.warehouse_id == warehouse.id)
        # Bloquea la fila hasta el commit: dos guardados a la vez no registran la misma cantidad anterior.
        .with_for_update()
        .first()
    )
    created = item is None
    previous = None if created else item.quantity
    if created:
        item = Inventory(product_id=product.id, warehouse_id=warehouse.id)
        db.add(item)
    item.quantity = payload.quantity
    item.minimum_quantity = payload.minimum_quantity

    try:
        # flush da id a una fila nueva; create_event confirma existencias y evento en un solo commit.
        db.flush()
        create_event(
            db=db,
            company_id=user.company_id,
            event_type="inventory.created" if created else "inventory.updated",
            entity_type="inventory",
            entity_id=item.id,
            description=describe_inventory_event(
                product.name, warehouse.name, payload.quantity, payload.minimum_quantity, previous
            ),
        )
        db.refresh(item)
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="No se pudieron guardar estas existencias")

    return {
        "id": item.id,
        "product_id": item.product_id,
        "product_name": product.name,
        "warehouse_id": item.warehouse_id,
        "warehouse_name": warehouse.name,
        "quantity": item.quantity,
        "minimum_quantity": item.minimum_quantity,
        "created": created,
    }
