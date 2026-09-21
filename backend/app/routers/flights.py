from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from fastapi import HTTPException
from backend.app.models.stand_allocation import StandAllocation
from backend.app.services.allocation import (
    calculate_occupancy_window,
    get_aircraft_category,
    get_active_contact_gates,
    get_active_remote_stands,
    get_existing_stand_allocations,
    select_stand,
    create_stand_allocation,
    calculate_bus_usage_window,
    calculate_buses_required,
    get_active_buses,
    get_existing_bus_allocations,
    select_buses,
    calculate_remaining_buses,
    create_bus_allocations,
)
from backend.app.db.database import SessionLocal
from backend.app.models.flight import Flight
from backend.app.schemas.flight import FlightCreate, FlightResponse

router = APIRouter(
    prefix="/api/flights",
    tags=["Flights"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=FlightResponse)
def create_flight(
    flight_data: FlightCreate,
    db: Session = Depends(get_db)
):
    flight = Flight(
        flight_number=flight_data.flight_number,
        aircraft_code=flight_data.aircraft_code,
        scheduled_arrival=flight_data.scheduled_arrival,
        scheduled_departure=flight_data.scheduled_departure,
        passenger_count=flight_data.passenger_count,
        flight_type=flight_data.flight_type
    )

    db.add(flight)
    db.commit()
    db.refresh(flight)

    return flight


@router.post("/{flight_id}/allocate")
def allocate_flight(
    flight_id: int,
    db: Session = Depends(get_db)
):
    flight = db.query(Flight).filter(
        Flight.id == flight_id
    ).first()

    if not flight:
        raise HTTPException(
            status_code=404,
            detail="Flight not found"
        )

    existing_allocation = db.query(StandAllocation).filter(
        StandAllocation.flight_id == flight_id
    ).first()

    if existing_allocation:
        raise HTTPException(
            status_code=409,
            detail="Flight has already been allocated"
        )

    try:
        occupancy_start, occupancy_end = calculate_occupancy_window(
            flight.scheduled_arrival,
            flight.scheduled_departure
        )

        aircraft_category = get_aircraft_category(
            flight.aircraft_code
        )

        contact_gates = get_active_contact_gates(db)
        remote_stands = get_active_remote_stands(db)
        existing_allocations = get_existing_stand_allocations(db)

        selected_stand = select_stand(
            aircraft_category,
            flight.flight_type,
            occupancy_start,
            occupancy_end,
            flight.scheduled_arrival,
            flight.scheduled_departure,
            contact_gates,
            remote_stands,
            existing_allocations
        )

        if selected_stand is None:
            raise HTTPException(
                status_code=409,
                detail="Unable to allocate a suitable stand"
            )

        allocation = create_stand_allocation(
            db,
            flight,
            selected_stand
        )

        response = {
            "flight_id": flight.id,
            "flight_number": flight.flight_number,
            "aircraft_code": flight.aircraft_code,
            "flight_type": flight.flight_type,
            "allocated_stand": allocation.stand_code,
            "stand_type": allocation.stand_type,
            "allocation_status": allocation.allocation_status,
            "occupancy_start": allocation.occupancy_start,
            "occupancy_end": allocation.occupancy_end,
            "waiting_time": selected_stand["waiting_time"],
            "available_at": selected_stand["available_at"]
        }

        if allocation.stand_type == "Remote Stand":
            usage_start, usage_end = calculate_bus_usage_window(
                flight.scheduled_arrival,
                flight.scheduled_departure
            )

            buses_required = calculate_buses_required(
                flight.passenger_count
            )

            buses = get_active_buses(db)

            existing_bus_allocations = get_existing_bus_allocations(
                db
            )

            selected_buses = select_buses(
                buses,
                buses_required,
                usage_start,
                usage_end,
                existing_bus_allocations
            )

            buses_allocated = len(selected_buses)

            remaining_bus_requirement = calculate_remaining_buses(
                buses_required,
                buses_allocated
            )

            bus_allocations = create_bus_allocations(
                db,
                flight,
                selected_buses,
                usage_start,
                usage_end
            )

            response.update({
                "buses_required": buses_required,
                "buses_allocated": buses_allocated,
                "bus_details": [
                    allocation.bus_id
                    for allocation in bus_allocations
                ],
                "remaining_bus_requirement": remaining_bus_requirement
            })

        db.commit()

        return response

    except HTTPException:
        db.rollback()
        raise

    except Exception:
        db.rollback()
        raise


@router.get("/")
def get_flights(
    db: Session = Depends(get_db)
):
    flights = db.query(Flight).all()

    results = []

    for flight in flights:
        allocation = db.query(StandAllocation).filter(
            StandAllocation.flight_id == flight.id
        ).first()

        flight_data = {
            "id": flight.id,
            "flight_number": flight.flight_number,
            "aircraft_code": flight.aircraft_code,
            "scheduled_arrival": flight.scheduled_arrival,
            "scheduled_departure": flight.scheduled_departure,
            "passenger_count": flight.passenger_count,
            "flight_type": flight.flight_type,
            "allocation_status": (
                allocation.allocation_status
                if allocation
                else "NOT_ALLOCATED"
            ),
            "allocated_stand": (
                allocation.stand_code
                if allocation
                else None
            ),
            "stand_type": (
                allocation.stand_type
                if allocation
                else None
            )
        }

        results.append(flight_data)

    return results


@router.get("/{flight_id}")
def get_flight(
    flight_id: int,
    db: Session = Depends(get_db)
):
    flight = db.query(Flight).filter(
        Flight.id == flight_id
    ).first()

    if not flight:
        raise HTTPException(
            status_code=404,
            detail="Flight not found"
        )

    allocation = db.query(StandAllocation).filter(
        StandAllocation.flight_id == flight.id
    ).first()

    return {
        "id": flight.id,
        "flight_number": flight.flight_number,
        "aircraft_code": flight.aircraft_code,
        "scheduled_arrival": flight.scheduled_arrival,
        "scheduled_departure": flight.scheduled_departure,
        "passenger_count": flight.passenger_count,
        "flight_type": flight.flight_type,
        "allocation_status": (
            allocation.allocation_status
            if allocation
            else "NOT_ALLOCATED"
        ),
        "allocated_stand": (
            allocation.stand_code
            if allocation
            else None
        ),
        "stand_type": (
            allocation.stand_type
            if allocation
            else None
        )
    }
