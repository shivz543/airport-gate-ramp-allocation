from backend.app.schemas.admin import (
    ContactGateCreate,
    ContactGateUpdate,
    RemoteStandCreate,
    RemoteStandUpdate,
    BusCreate,
    BusUpdate,
)
from fastapi import APIRouter, Depends, HTTPException
from backend.app.services.auth import get_current_admin
from sqlalchemy.orm import Session

from backend.app.db.database import SessionLocal
from backend.app.models.contact_gate import ContactGate
from backend.app.models.remote_stand import RemoteStand
from backend.app.models.bus import Bus

router = APIRouter(
    prefix="/api/admin",
    tags=["Admin"],
    dependencies=[Depends(get_current_admin)],
)


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


@router.post("/contact-gates")
def create_contact_gate(
    gate_data: ContactGateCreate,
    db: Session = Depends(get_db)
):
    gate = ContactGate(
        gate_code=gate_data.gate_code,
aircraft_compatibility=gate_data.aircraft_compatibility,
immigration_available=gate_data.immigration_available,
active=gate_data.active
    )

    db.add(gate)
    db.commit()
    db.refresh(gate)

    return gate
@router.get("/contact-gates")
def get_contact_gates(
    db: Session = Depends(get_db)
):
    gates = db.query(ContactGate).filter(
        ContactGate.active == True
    ).all()

    return gates
@router.put("/contact-gates/{gate_code}")
def update_contact_gate(
    gate_code: str,
    gate_data: ContactGateUpdate,
    db: Session = Depends(get_db)
):
    gate = db.query(ContactGate).filter(
        ContactGate.gate_code == gate_code
    ).first()

    if not gate:
        raise HTTPException(
            status_code=404,
            detail="Contact gate not found"
        )

    if gate_data.aircraft_compatibility is not None:
        gate.aircraft_compatibility = gate_data.aircraft_compatibility

    if gate_data.immigration_available is not None:
        gate.immigration_available = gate_data.immigration_available

    if gate_data.active is not None:
        gate.active = gate_data.active

    db.commit()
    db.refresh(gate)

    return gate
@router.post("/remote-stands")
def create_remote_stand(
    stand_data: RemoteStandCreate,
    db: Session = Depends(get_db)
):
    stand = RemoteStand(
        stand_code=stand_data.stand_code,
        aircraft_compatibility=stand_data.aircraft_compatibility,
        immigration_available=stand_data.immigration_available,
        active=stand_data.active
    )

    db.add(stand)
    db.commit()
    db.refresh(stand)

    return stand
@router.get("/remote-stands")
def get_remote_stands(
    db: Session = Depends(get_db)
):
    stands = db.query(RemoteStand).filter(
        RemoteStand.active == True
    ).all()

    return stands
@router.put("/remote-stands/{stand_code}")
def update_remote_stand(
    stand_code: str,
    stand_data: RemoteStandUpdate,
    db: Session = Depends(get_db)
):
    stand = db.query(RemoteStand).filter(
        RemoteStand.stand_code == stand_code
    ).first()

    if not stand:
        raise HTTPException(
            status_code=404,
            detail="Remote stand not found"
        )

    if stand_data.aircraft_compatibility is not None:
        stand.aircraft_compatibility = stand_data.aircraft_compatibility

    if stand_data.immigration_available is not None:
        stand.immigration_available = stand_data.immigration_available

    if stand_data.active is not None:
        stand.active = stand_data.active

    db.commit()
    db.refresh(stand)

    return stand
@router.post("/buses")
def create_bus(
    bus_data: BusCreate,
    db: Session = Depends(get_db)
):
    bus = Bus(
        bus_id=bus_data.bus_id,
        capacity=bus_data.capacity,
        active=bus_data.active 
    )

    db.add(bus)
    db.commit()
    db.refresh(bus)

    return bus
@router.get("/buses")
def get_buses(
    db: Session = Depends(get_db)
):
    buses = db.query(Bus).filter(
        Bus.active == True
    ).all()

    return buses
@router.put("/buses/{bus_id}")
def update_bus(
    bus_id: str,
    bus_data: BusUpdate,
    db: Session = Depends(get_db)
):
    bus = db.query(Bus).filter(
        Bus.bus_id == bus_id
    ).first()

    if not bus:
        raise HTTPException(
            status_code=404,
            detail="Bus not found"
        )

    if bus_data.capacity is not None:
        bus.capacity = bus_data.capacity

    if bus_data.active is not None:
        bus.active = bus_data.active

    db.commit()
    db.refresh(bus)

    return bus