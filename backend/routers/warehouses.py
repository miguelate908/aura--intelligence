from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import Company, Warehouse
from schemas import WarehouseCreate, WarehouseUpdate

from services.relationships import create_relationship
from services.events import create_event, describe_record_event
from services.records import delete_record, update_record
from core.security import get_current_user, require_company_access
from models import User


router = APIRouter(
    prefix="/warehouses",
    tags=["Warehouses"],
    dependencies=[Depends(get_current_user)],
)


@router.post("/")
def create_warehouse(
    warehouse: WarehouseCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    require_company_access(warehouse.company_id, current_user)
    company = (
        db.query(Company)
        .filter(Company.id == warehouse.company_id)
        .first()
    )

    if company is None:
        raise HTTPException(
            status_code=404,
            detail="Empresa no encontrada"
        )

    new_warehouse = Warehouse(
        company_id=warehouse.company_id,
        name=warehouse.name,
        location=warehouse.location
    )

    db.add(new_warehouse)
    db.commit()
    db.refresh(new_warehouse)

    # Crear relación automática:
    # Company -> operates -> Warehouse
    create_relationship(
        db=db,
        company_id=company.id,
        source_type="company",
        source_id=company.id,
        relationship_type="operates",
        target_type="warehouse",
        target_id=new_warehouse.id
    )

    # Crear evento automático
    create_event(
        db=db,
        company_id=company.id,
        event_type="warehouse.created",
        entity_type="warehouse",
        entity_id=new_warehouse.id,
        description=describe_record_event("warehouse", new_warehouse.name, "created")
    )

    return new_warehouse


@router.get("/")
def get_warehouses(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return db.query(Warehouse).filter(Warehouse.company_id == current_user.company_id).order_by(Warehouse.id).all()


@router.put("/{record_id}")
def update_warehouse(
    record_id: int,
    payload: WarehouseUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return update_record(db, Warehouse, record_id, current_user.company_id, payload.model_dump(), "warehouse", "Bodega no encontrada")


@router.delete("/{record_id}", status_code=204)
def delete_warehouse(
    record_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    delete_record(db, Warehouse, record_id, current_user.company_id, "warehouse", "Bodega no encontrada")
