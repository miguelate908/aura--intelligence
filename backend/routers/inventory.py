import re
from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from core.security import get_current_user
from database import get_db
from models import Event, Inventory, Product, User, Warehouse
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
        .first()
    )
    created = item is None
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
                product.name, warehouse.name, payload.quantity, payload.minimum_quantity, created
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


# --- Importación masiva de existencias (carga inicial de pilotos) ---------------------------

MAX_IMPORT_ROWS = 5000
MAX_IMPORT_ERRORS = 50
_INT_THOUSANDS = re.compile(r"^\d{1,3}([.,]\d{3})+$")  # 1.200 · 1,200


class InventoryImportRequest(BaseModel):
    rows: list[dict[str, Any]] = Field(min_length=1, max_length=MAX_IMPORT_ROWS)


def _text(value: Any) -> str:
    return value.strip() if isinstance(value, str) else ("" if value is None else str(value).strip())


def _parse_quantity(value: Any, label: str, required: bool) -> int:
    """Entero >= 0. Acepta separador de miles ("1.200") y vacío solo si no es obligatorio."""
    if isinstance(value, bool):
        raise ValueError(f"{label}: debe ser un número entero")
    if isinstance(value, int):
        number = value
    elif isinstance(value, float) and value.is_integer():
        number = int(value)
    else:
        text = _text(value).replace(" ", "")
        if text == "":
            if required:
                raise ValueError(f"{label}: es obligatorio")
            return 0
        if _INT_THOUSANDS.match(text):
            text = text.replace(".", "").replace(",", "")
        if not text.isdigit():
            raise ValueError(f"{label}: debe ser un número entero mayor o igual a 0 (valor «{_text(value)}»)")
        number = int(text)
    if number < 0:
        raise ValueError(f"{label}: no puede ser negativo")
    return number


@router.post("/import")
def import_inventory(
    body: InventoryImportRequest,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    """Crea o actualiza existencias por SKU y nombre de bodega. Todo o nada.

    Cada fila: {"sku", "warehouse", "quantity", "minimum_quantity"}. El producto y la bodega
    deben existir en la empresa del token; si una fila falla, no se guarda ninguna.
    """
    cid = user.company_id
    products: dict[str, list[Product]] = {}
    for product in db.query(Product).filter(Product.company_id == cid):
        products.setdefault(product.sku.strip().casefold(), []).append(product)
    warehouses: dict[str, list[Warehouse]] = {}
    for warehouse in db.query(Warehouse).filter(Warehouse.company_id == cid):
        warehouses.setdefault(warehouse.name.strip().casefold(), []).append(warehouse)

    errors: list[dict[str, Any]] = []
    valid: list[tuple[Product, Warehouse, int, int]] = []
    seen: set[tuple[int, int]] = set()
    for index, raw in enumerate(body.rows, start=1):
        sku, warehouse_name = _text(raw.get("sku")), _text(raw.get("warehouse"))
        problems: list[str] = []
        product = warehouse = None
        if not sku:
            problems.append("SKU: es obligatorio")
        else:
            matches = products.get(sku.casefold(), [])
            if not matches:
                problems.append(f"No existe un producto con SKU {sku}")
            elif len(matches) > 1:
                problems.append(f"Hay {len(matches)} productos con SKU {sku}; corrígelos antes de importar")
            else:
                product = matches[0]
        if not warehouse_name:
            problems.append("Bodega: es obligatoria")
        else:
            matches = warehouses.get(warehouse_name.casefold(), [])
            if not matches:
                problems.append(f"No existe una bodega llamada «{warehouse_name}»")
            elif len(matches) > 1:
                problems.append(f"Hay {len(matches)} bodegas llamadas «{warehouse_name}»; renómbralas antes de importar")
            else:
                warehouse = matches[0]
        quantity = minimum = 0
        try:
            quantity = _parse_quantity(raw.get("quantity"), "Existencias", required=True)
        except ValueError as exc:
            problems.append(str(exc))
        try:
            minimum = _parse_quantity(raw.get("minimum_quantity"), "Mínimo", required=False)
        except ValueError as exc:
            problems.append(str(exc))
        if product is not None and warehouse is not None:
            key = (product.id, warehouse.id)
            if key in seen:
                problems.append(f"SKU {sku} en «{warehouse_name}» está repetido en el archivo")
            seen.add(key)

        if problems:
            errors.append({"row": index, "error": "; ".join(problems)})
            if len(errors) >= MAX_IMPORT_ERRORS:
                break
        else:
            valid.append((product, warehouse, quantity, minimum))

    if errors:
        raise HTTPException(status_code=422, detail={"message": "No se importó ninguna fila", "errors": errors})

    existing = {
        (item.product_id, item.warehouse_id): item
        for item in db.query(Inventory)
        .join(Product, Product.id == Inventory.product_id)
        .filter(Product.company_id == cid)
    }
    created = updated = 0
    try:
        for product, warehouse, quantity, minimum in valid:
            item = existing.get((product.id, warehouse.id))
            if item is None:
                item = Inventory(product_id=product.id, warehouse_id=warehouse.id)
                db.add(item)
                created += 1
            else:
                updated += 1
            item.quantity = quantity
            item.minimum_quantity = minimum
        db.add(Event(
            company_id=cid,
            event_type="inventory.imported",
            entity_type="inventory",
            description=f"Importación de existencias: {created} registrada(s), {updated} actualizada(s)",
        ))
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="No se pudieron guardar estas existencias; inténtalo de nuevo")

    return {"imported": created + updated, "created": created, "updated": updated}
