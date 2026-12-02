from sqlalchemy.orm import Session

from models import Event

# Descripciones visibles para el cliente (historial y actividad reciente), en español
# y con la concordancia de género de cada entidad. event_type no cambia.
_ENTITY_LABELS = {
    "customer": ("Cliente", "o"),
    "product": ("Producto", "o"),
    "warehouse": ("Bodega", "a"),
}
_ACTIONS = {"created": "cread", "updated": "actualizad", "deleted": "eliminad"}


def describe_record_event(entity_type: str, name: str, action: str) -> str:
    """Ej.: describe_record_event("warehouse", "Norte", "created") -> "Bodega «Norte» creada"."""
    label, ending = _ENTITY_LABELS.get(entity_type, (entity_type.capitalize(), "o"))
    return f"{label} «{name}» {_ACTIONS[action]}{ending}"


def describe_inventory_event(product: str, warehouse: str, quantity: int, minimum: int, created: bool) -> str:
    """Ej.: "Existencias de «Tornillo» en «Norte» registradas: 10 (mínimo 3)"."""
    action = "registradas" if created else "actualizadas"
    return f"Existencias de «{product}» en «{warehouse}» {action}: {quantity} (mínimo {minimum})"


def create_event(
    db: Session,
    company_id: int,
    event_type: str,
    entity_type: str | None = None,
    entity_id: int | None = None,
    description: str | None = None,
):
    event = Event(
        company_id=company_id,
        event_type=event_type,
        entity_type=entity_type,
        entity_id=entity_id,
        description=description,
    )

    db.add(event)
    db.commit()
    db.refresh(event)

    return event