"""Importación masiva de clientes, productos, bodegas y existencias (carga inicial de pilotos).

El panel convierte el CSV en filas JSON. La importación es todo o nada: si una fila
falla, no se guarda ninguna y se devuelve la lista de errores por fila.
"""
import re
from typing import Any

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field, ValidationError
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from core.security import get_current_user
from database import get_db
from models import Customer, Event, Inventory, Product, Relationship, User, Warehouse
from schemas import CustomerCreate, ProductCreate, WarehouseCreate

router = APIRouter(prefix="/import", tags=["Import"])

MAX_ROWS = 5000
MAX_ERRORS = 50

# entidad -> (esquema, modelo, campos, relación empresa -> entidad, etiqueta)
ENTITIES: dict[str, tuple[type[BaseModel], type, tuple[str, ...], str, str]] = {
    "customers": (CustomerCreate, Customer, ("name", "email", "phone"), "has_customer", "cliente"),
    "products": (ProductCreate, Product, ("sku", "name", "price"), "owns", "producto"),
    "warehouses": (WarehouseCreate, Warehouse, ("name", "location"), "operates", "bodega"),
}


_THOUSANDS_DOT = re.compile(r"^-?\d{1,3}(\.\d{3})+(,\d+)?$")    # 150.000 · 1.250,75 (Colombia)
_THOUSANDS_COMMA = re.compile(r"^-?\d{1,3}(,\d{3})+(\.\d+)?$")  # 150,000 · 1,250.75


def normalize_price(value: str) -> str:
    """Convierte un precio escrito como texto a número con punto decimal.

    Replica toNumber() del panel (frontend/src/pages/Resource.tsx) para que cualquier
    cliente de la API obtenga el mismo resultado: "150.000" es ciento cincuenta mil, no 150.
    """
    t = re.sub(r"[\s$]", "", value)
    if _THOUSANDS_DOT.match(t):
        return t.replace(".", "").replace(",", ".")
    if _THOUSANDS_COMMA.match(t):
        return t.replace(",", "")
    return t.replace(",", ".")


class ImportRequest(BaseModel):
    rows: list[dict[str, Any]] = Field(min_length=1, max_length=MAX_ROWS)


def _clean(row: dict[str, Any], fields: tuple[str, ...]) -> dict[str, Any]:
    out = {}
    for key in fields:
        value = row.get(key)
        if isinstance(value, str):
            value = value.strip()
        if value not in (None, ""):
            out[key] = value
    return out


def _whole_number(value: Any, label: str) -> int | None:
    """Cantidad entera >= 0. Acepta "1.250" (miles, Colombia), "1,250" y "10,0".

    Devuelve None si la celda está vacía; quien llama decide si eso es un error.
    """
    if value is None or (isinstance(value, str) and value.strip() == ""):
        return None
    if isinstance(value, bool):
        raise ValueError(f"{label}: debe ser un número entero")
    text = normalize_price(value) if isinstance(value, str) else str(value)
    try:
        number = float(text)
    except ValueError:
        raise ValueError(f"{label}: «{value}» no es un número") from None
    if not number.is_integer():
        raise ValueError(f"{label}: debe ser un número entero, sin decimales")
    if number < 0:
        raise ValueError(f"{label}: no puede ser negativo")
    if number > 2_147_483_647:
        raise ValueError(f"{label}: es demasiado grande")
    return int(number)


def _key(value: Any) -> str:
    return " ".join(str(value).split()).lower() if value is not None else ""


@router.post("/inventory")
def import_inventory(
    body: ImportRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Existencias por SKU y nombre de bodega. Crea o actualiza; todo o nada.

    `system_quantity` (opcional, columna «En sistema» de la hoja de conteo) es la cantidad que había
    al exportar. Si ya no coincide con la actual, se responde 409 en vez de pisar el cambio posterior.
    """
    cid = current_user.company_id  # siempre la empresa del token

    products: dict[str, list[Product]] = {}
    for product in db.query(Product).filter(Product.company_id == cid):
        products.setdefault(_key(product.sku), []).append(product)
    warehouses: dict[str, list[Warehouse]] = {}
    for warehouse in db.query(Warehouse).filter(Warehouse.company_id == cid):
        warehouses.setdefault(_key(warehouse.name), []).append(warehouse)

    errors: list[dict[str, Any]] = []
    # minimum None = celda vacía: se conserva el mínimo actual (0 si la existencia es nueva).
    valid: list[tuple[Product, Warehouse, int, int | None]] = []
    exported: dict[tuple[int, int], tuple[int, int]] = {}  # (producto, bodega) -> (fila, «En sistema»)
    seen: set[tuple[int, int]] = set()
    for index, raw in enumerate(body.rows, start=1):
        sku, name = _key(raw.get("sku")), _key(raw.get("warehouse"))
        problems = []
        if not sku:
            problems.append("falta el SKU")
        elif sku not in products:
            problems.append(f"el SKU {str(raw.get('sku')).strip()} no existe en tus productos")
        elif len(products[sku]) > 1:
            problems.append(f"el SKU {str(raw.get('sku')).strip()} está repetido en tus productos")
        if not name:
            problems.append("falta la bodega")
        elif name not in warehouses:
            problems.append(f"la bodega «{str(raw.get('warehouse')).strip()}» no existe")
        elif len(warehouses[name]) > 1:
            problems.append(f"hay varias bodegas llamadas «{str(raw.get('warehouse')).strip()}»")
        try:
            quantity = _whole_number(raw.get("quantity"), "Existencias")
            if quantity is None:
                problems.append("faltan las existencias")
        except ValueError as exc:
            problems.append(str(exc))
        try:
            minimum = _whole_number(raw.get("minimum_quantity"), "Mínimo")
        except ValueError as exc:
            problems.append(str(exc))
        try:
            system = _whole_number(raw.get("system_quantity"), "En sistema")
        except ValueError as exc:
            problems.append(str(exc))
        if not problems:
            product, warehouse = products[sku][0], warehouses[name][0]
            if (product.id, warehouse.id) in seen:
                problems.append(f"SKU {product.sku} en «{warehouse.name}» repetido en el archivo")
            else:
                seen.add((product.id, warehouse.id))
                valid.append((product, warehouse, quantity, minimum))
                if system is not None:
                    exported[(product.id, warehouse.id)] = (index, system)
        if problems:
            errors.append({"row": index, "error": "; ".join(problems)})
        if len(errors) >= MAX_ERRORS:
            break

    if errors:
        raise HTTPException(status_code=422, detail={"message": "No se importó ninguna fila", "errors": errors})

    product_ids = {p.id for p, _, _, _ in valid}
    current = {
        (item.product_id, item.warehouse_id): item
        for item in (
            db.query(Inventory)
            .join(Product, Product.id == Inventory.product_id)
            .join(Warehouse, Warehouse.id == Inventory.warehouse_id)
            .filter(
                Inventory.product_id.in_(product_ids),
                Product.company_id == cid,
                Warehouse.company_id == cid,
            )
            # Bloquea las filas hasta confirmar: nadie las cambia entre la comparación y el guardado.
            .order_by(Inventory.id)
            .with_for_update(of=Inventory)
        )
    }

    stale: list[dict[str, Any]] = []
    for product, warehouse, quantity, _ in valid:
        row = exported.get((product.id, warehouse.id))
        if row is None:
            continue
        index, system = row
        item = current.get((product.id, warehouse.id))
        now = item.quantity if item is not None else 0
        # Si la cantidad actual ya es la contada (p. ej. al reimportar el mismo archivo) no se pisa nada.
        if now != system and now != quantity:
            stale.append({
                "row": index,
                "error": f"{product.sku} en «{warehouse.name}»: la hoja partía de {system}, ahora hay {now} y contaste {quantity}",
            })
    if stale:
        db.rollback()
        raise HTTPException(status_code=409, detail={
            "message": f"No se importó ninguna fila: {len(stale)} existencia(s) cambiaron después de exportar la hoja",
            "stale": True,
            "errors": stale[:MAX_ERRORS],
        })

    created = updated = 0
    # Existencias que ya estaban registradas y cambian de cantidad: el resultado de un conteo físico.
    differences: list[dict[str, Any]] = []
    try:
        for product, warehouse, quantity, minimum in valid:
            item = current.get((product.id, warehouse.id))
            if item is None:
                item = Inventory(product_id=product.id, warehouse_id=warehouse.id)
                db.add(item)
                created += 1
            else:
                updated += 1
                if item.quantity != quantity:
                    differences.append({
                        "sku": product.sku,
                        "product_name": product.name,
                        "warehouse_name": warehouse.name,
                        "previous": item.quantity,
                        "quantity": quantity,
                        "difference": quantity - item.quantity,
                    })
            item.quantity = quantity
            if minimum is not None:
                item.minimum_quantity = minimum
            elif item.minimum_quantity is None:
                item.minimum_quantity = 0
        description = f"Importación de existencias: {created} nueva(s) y {updated} actualizada(s)"
        if differences:
            over = sum(d["difference"] for d in differences if d["difference"] > 0)
            short = -sum(d["difference"] for d in differences if d["difference"] < 0)
            description += f". {len(differences)} con diferencia: {over} de más y {short} de menos"
        db.add(Event(
            company_id=cid,
            event_type="inventory.imported",
            entity_type="inventory",
            description=description,
        ))
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="No se pudieron guardar las existencias por un conflicto de integridad.",
        ) from None
    except Exception:
        db.rollback()
        raise

    return {"imported": created + updated, "created": created, "updated": updated, "differences": differences}


@router.post("/{entity}")
def import_rows(
    entity: str,
    body: ImportRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if entity not in ENTITIES:
        raise HTTPException(status_code=404, detail="Tipo de importación no soportado")
    schema, model, fields, rel_type, label = ENTITIES[entity]
    cid = current_user.company_id  # siempre la empresa del token

    errors: list[dict[str, Any]] = []
    valid: list[BaseModel] = []
    seen_skus: set[str] = set()
    existing_skus: set[str] = set()
    if entity == "products":
        existing_skus = {s for (s,) in db.query(Product.sku).filter(Product.company_id == cid)}

    for index, raw in enumerate(body.rows, start=1):
        data = _clean(raw, fields)
        if entity == "products" and isinstance(data.get("price"), str):
            data["price"] = normalize_price(data["price"])
        try:
            item = schema(company_id=cid, **data)
        except ValidationError as exc:
            msg = "; ".join(f"{'.'.join(map(str, e['loc']))}: {e['msg']}" for e in exc.errors())
            errors.append({"row": index, "error": msg})
        else:
            if entity == "products":
                if item.sku in existing_skus:
                    errors.append({"row": index, "error": f"El SKU {item.sku} ya existe"})
                    continue
                if item.sku in seen_skus:
                    errors.append({"row": index, "error": f"SKU {item.sku} repetido en el archivo"})
                    continue
                seen_skus.add(item.sku)
            valid.append(item)
        if len(errors) >= MAX_ERRORS:
            break

    if errors:
        raise HTTPException(status_code=422, detail={"message": "No se importó ninguna fila", "errors": errors})

    try:
        records = [model(company_id=cid, **item.model_dump(exclude={"company_id"})) for item in valid]
        db.add_all(records)
        db.flush()
        db.add_all(
            Relationship(
                company_id=cid,
                source_type="company",
                source_id=cid,
                relationship_type=rel_type,
                target_type=entity[:-1],
                target_id=r.id,
            )
            for r in records
        )
        db.add(Event(
            company_id=cid,
            event_type=f"{entity[:-1]}.imported",
            entity_type=entity[:-1],
            description=f"Importación de {len(records)} registro(s) de {label}",
        ))
        db.commit()
    except Exception:
        db.rollback()
        raise

    return {"imported": len(records)}
