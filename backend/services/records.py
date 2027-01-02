"""Alta, edición y eliminación de registros de una empresa (clientes, productos, bodegas).

Siempre filtra por company_id del usuario: un registro de otra empresa responde 404,
igual que si no existiera. Al eliminar se borran también sus relaciones del grafo
y sus existencias (el evento de eliminación anota cuántas unidades había);
los eventos se conservan como historial y se registra uno nuevo de eliminación.
"""
from fastapi import HTTPException
from sqlalchemy.orm import Session

from models import Inventory, Relationship
from services.events import create_event, describe_record_event
from services.relationships import create_relationship


def create_record(db: Session, record, entity_type: str, relationship_type: str):
    """Guarda el registro, su relación con la empresa y su evento en una sola transacción.
    Si algo falla no queda nada a medias, y el usuario puede reintentar sin duplicar el dato."""
    db.add(record)
    db.flush()  # asigna el id sin confirmar todavía
    create_relationship(
        db=db,
        company_id=record.company_id,
        source_type="company",
        source_id=record.company_id,
        relationship_type=relationship_type,
        target_type=entity_type,
        target_id=record.id,
        commit=False,
    )
    create_event(
        db=db,
        company_id=record.company_id,
        event_type=f"{entity_type}.created",
        entity_type=entity_type,
        entity_id=record.id,
        description=describe_record_event(entity_type, record.name, "created"),
    )
    db.refresh(record)
    return record


def _get_owned(db: Session, model, record_id: int, company_id: int, not_found: str, lock: bool = False):
    query = db.query(model).filter(model.id == record_id, model.company_id == company_id)
    record = (query.with_for_update() if lock else query).first()
    if record is None:
        raise HTTPException(status_code=404, detail=not_found)
    return record


def update_record(db: Session, model, record_id: int, company_id: int, data: dict, entity_type: str, not_found: str):
    record = _get_owned(db, model, record_id, company_id, not_found)
    for field, value in data.items():
        setattr(record, field, value)
    # create_event confirma en una sola transacción el registro y su evento.
    create_event(
        db=db,
        company_id=company_id,
        event_type=f"{entity_type}.updated",
        entity_type=entity_type,
        entity_id=record.id,
        description=describe_record_event(entity_type, record.name, "updated"),
    )
    return record


def _delete_stock(db: Session, entity_type: str, record_id: int) -> str:
    """Borra las existencias de un producto o una bodega y devuelve el texto que las deja en el historial.
    Ej.: " con sus existencias: 15 unidad(es) en 2 bodega(s)". Vacío si no había unidades."""
    if entity_type == "product":
        column, other = Inventory.product_id, "bodega(s)"
    elif entity_type == "warehouse":
        column, other = Inventory.warehouse_id, "producto(s)"
    else:
        return ""
    # Bloquea las filas: un guardado simultáneo no puede cambiar la cantidad entre la suma y el borrado.
    rows = db.query(Inventory).filter(column == record_id).order_by(Inventory.id).with_for_update().all()
    db.query(Inventory).filter(column == record_id).delete(synchronize_session=False)
    stocked = [row.quantity for row in rows if row.quantity]
    return f" con sus existencias: {sum(stocked)} unidad(es) en {len(stocked)} {other}" if stocked else ""


def delete_record(db: Session, model, record_id: int, company_id: int, entity_type: str, not_found: str) -> None:
    # Con el registro bloqueado no se le pueden crear existencias nuevas mientras se elimina.
    record = _get_owned(db, model, record_id, company_id, not_found, lock=True)
    description = describe_record_event(entity_type, record.name, "deleted")
    description += _delete_stock(db, entity_type, record_id)
    db.query(Relationship).filter(
        Relationship.company_id == company_id,
        (
            ((Relationship.source_type == entity_type) & (Relationship.source_id == record_id))
            | ((Relationship.target_type == entity_type) & (Relationship.target_id == record_id))
        ),
    ).delete(synchronize_session=False)
    db.delete(record)
    # Las relaciones, las existencias, el registro y el evento comparten el mismo commit.
    create_event(
        db=db,
        company_id=company_id,
        event_type=f"{entity_type}.deleted",
        entity_type=entity_type,
        entity_id=record_id,
        description=description,
    )
