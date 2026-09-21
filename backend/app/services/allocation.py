
from backend.app.models.stand_allocation import StandAllocation
import math
from datetime import datetime, timedelta
from sqlalchemy import select
from backend.app.models.bus import Bus
from backend.app.models.bus_allocation import BusAllocation
from backend.app.models.contact_gate import ContactGate
from backend.app.models.remote_stand import RemoteStand

def calculate_occupancy_window(
    scheduled_arrival: datetime,
    scheduled_departure: datetime
) -> tuple[datetime, datetime]:
    occupancy_start = scheduled_arrival - timedelta(minutes=15)
    occupancy_end = scheduled_departure + timedelta(minutes=15)

    return occupancy_start, occupancy_end
def is_stand_compatible(
    aircraft_category: str,
    stand_compatibility: str
) -> bool:
    aircraft_category = aircraft_category.upper()
    compatible_categories = {
        category.strip().upper()
        for category in stand_compatibility.split(",")
    }

    return aircraft_category in compatible_categories
def is_immigration_compatible(
    flight_type: str,
    immigration_available: bool
) -> bool:
    if flight_type == "International":
        return immigration_available

    return True
def is_stand_suitable(
    aircraft_category: str,
    flight_type: str,
    stand_compatibility: str,
    immigration_available: bool
) -> bool:
    return (
        is_stand_compatible(
            aircraft_category,
            stand_compatibility
        )
        and
        is_immigration_compatible(
            flight_type,
            immigration_available
        )
    )
def get_aircraft_category(aircraft_code: str) -> str:
    return aircraft_code[-1].upper()
def calculate_bus_usage_window(
    scheduled_arrival: datetime,
    scheduled_departure: datetime
) -> tuple[datetime, datetime]:
    usage_start = scheduled_arrival + timedelta(minutes=10)
    usage_end = scheduled_departure - timedelta(minutes=10)

    return usage_start, usage_end
def format_waiting_time(waiting_minutes: int) -> str:
    if waiting_minutes == 0:
        return "0 minutes"

    hours, minutes = divmod(waiting_minutes, 60)

    parts = []

    if hours == 1:
        parts.append("1 hour")
    elif hours > 1:
        parts.append(f"{hours} hours")

    if minutes == 1:
        parts.append("1 minute")
    elif minutes > 1:
        parts.append(f"{minutes} minutes")

    return " ".join(parts)
def calculate_buses_required(passenger_count: int) -> int:
    return math.ceil(passenger_count / 60)
def windows_overlap(
    existing_start: datetime,
    existing_end: datetime,
    new_start: datetime,
    new_end: datetime
) -> bool:
    return (
        existing_start < new_end
        and existing_end > new_start
    )
def get_active_contact_gates(db):
    return db.execute(
        select(ContactGate)
        .where(ContactGate.active.is_(True))
    ).scalars().all()
def get_active_remote_stands(db):
    return db.execute(
        select(RemoteStand)
        .where(RemoteStand.active.is_(True))
    ).scalars().all()
def get_active_buses(db):
    return db.execute(
        select(Bus)
        .where(Bus.active.is_(True))
    ).scalars().all()
def get_existing_bus_allocations(db):
    return db.execute(
        select(BusAllocation)
    ).scalars().all()
def get_available_buses(
    buses,
    usage_start,
    usage_end,
    existing_bus_allocations
):
    available_buses = []

    for bus in buses:
        bus_is_available = True

        for allocation in existing_bus_allocations:
            if allocation.bus_id != bus.bus_id:
                continue

            if windows_overlap(
                allocation.usage_start,
                allocation.usage_end,
                usage_start,
                usage_end
            ):
                bus_is_available = False
                break

        if bus_is_available:
            available_buses.append(bus)

    return available_buses
def select_buses(
    buses,
    required_count: int,
    usage_start,
    usage_end,
    existing_bus_allocations
):
    available_buses = get_available_buses(
        buses,
        usage_start,
        usage_end,
        existing_bus_allocations
    )

    selected_buses = available_buses[:required_count]

    return selected_buses
def calculate_remaining_buses(
    required_count: int,
    allocated_count: int
) -> int:
    return max(
        0,
        required_count - allocated_count
    )
def create_bus_allocations(
    db,
    flight,
    selected_buses,
    usage_start,
    usage_end
):
    allocations = []

    for bus in selected_buses:
        allocation = BusAllocation(
            flight_id=flight.id,
            bus_id=bus.bus_id,
            usage_start=usage_start,
            usage_end=usage_end
        )

        db.add(allocation)
        allocations.append(allocation)

    db.commit()

    for allocation in allocations:
        db.refresh(allocation)

    return allocations
def get_existing_stand_allocations(db):
    return db.execute(
        select(StandAllocation)
    ).scalars().all()
def is_stand_available(
    stand_code: str,
    occupancy_start: datetime,
    occupancy_end: datetime,
    existing_allocations
) -> bool:
    for allocation in existing_allocations:
        if allocation.stand_code != stand_code:
            continue

        if windows_overlap(
            allocation.occupancy_start,
            allocation.occupancy_end,
            occupancy_start,
            occupancy_end
        ):
            return False

    return True
def get_suitable_contact_gates(
    aircraft_category: str,
    flight_type: str,
    contact_gates
):
    return [
        gate
        for gate in contact_gates
        if is_stand_suitable(
            aircraft_category,
            flight_type,
            gate.aircraft_compatibility,
            gate.immigration_available
        )
    ]
def get_suitable_remote_stands(
    aircraft_category: str,
    flight_type: str,
    remote_stands
):
    return [
        stand
        for stand in remote_stands
        if is_stand_suitable(
            aircraft_category,
            flight_type,
            stand.aircraft_compatibility,
            stand.immigration_available
        )
    ]
def is_candidate_stand(
    stand,
    aircraft_category: str,
    flight_type: str,
    occupancy_start: datetime,
    occupancy_end: datetime,
    existing_allocations
) -> bool:
    if not is_stand_suitable(
        aircraft_category,
        flight_type,
        stand.aircraft_compatibility,
        stand.immigration_available
    ):
        return False

    stand_code = getattr(
        stand,
        "stand_code",
        getattr(stand, "gate_code", None)
    )

    return is_stand_available(
        stand_code,
        occupancy_start,
        occupancy_end,
        existing_allocations
    )
def get_stand_available_at(
    stand_code: str,
    required_start: datetime,
    required_end: datetime,
    existing_allocations
) -> datetime:
    relevant_allocations = [
        allocation
        for allocation in existing_allocations
        if allocation.stand_code == stand_code
    ]

    relevant_allocations.sort(
        key=lambda allocation: allocation.occupancy_start
    )

    available_at = required_start

    for allocation in relevant_allocations:
        if allocation.occupancy_end <= available_at:
            continue

        if allocation.occupancy_start >= available_at:
            if allocation.occupancy_start - available_at >= (
                required_end - required_start
            ):
                break

        available_at = allocation.occupancy_end

    return available_at
def select_stand(
    aircraft_category: str,
    flight_type: str,
    occupancy_start: datetime,
    occupancy_end: datetime,
    scheduled_arrival: datetime,
    scheduled_departure: datetime,
    contact_gates,
    remote_stands,
    existing_allocations
):
    candidates = []

    for gate in contact_gates:
        if not is_stand_suitable(
            aircraft_category,
            flight_type,
            gate.aircraft_compatibility,
            gate.immigration_available
        ):
            continue

        available_at = get_stand_available_at(
            gate.gate_code,
            occupancy_start,
            occupancy_end,
            existing_allocations
        )

        candidates.append(
            {
                "stand_code": gate.gate_code,
                "stand_type": "Contact Gate",
                "available_at": available_at
            }
        )

    for stand in remote_stands:
        if not is_stand_suitable(
            aircraft_category,
            flight_type,
            stand.aircraft_compatibility,
            stand.immigration_available
        ):
            continue

        available_at = get_stand_available_at(
            stand.stand_code,
            occupancy_start,
            occupancy_end,
            existing_allocations
        )

        candidates.append(
            {
                "stand_code": stand.stand_code,
                "stand_type": "Remote Stand",
                "available_at": available_at
            }
        )

    if not candidates:
     return None

    candidates = [
     candidate
     for candidate in candidates
     if candidate["available_at"] <= scheduled_departure
]

    if not candidates:
     return None

    candidates.sort(
      key=lambda candidate: (
        candidate["available_at"],
        0 if candidate["stand_type"] == "Contact Gate" else 1
       )
    )

    selected = candidates[0]

    waiting_minutes = max(
        0,
        int(
            (
                selected["available_at"] - scheduled_arrival
            ).total_seconds() / 60
        )
    )

    selected["waiting_minutes"] = waiting_minutes
    selected["waiting_time"] = format_waiting_time(waiting_minutes)

    return selected
def create_stand_allocation(
    db,
    flight,
    selected_stand
):
    allocation_status = (
        "Waiting for Stand"
        if selected_stand["waiting_minutes"] > 0
        else "Allocated"
    )

    occupancy_start = (
        selected_stand["available_at"]
        if allocation_status == "Waiting for Stand"
        else flight.scheduled_arrival - timedelta(minutes=15)
    )

    allocation = StandAllocation(
        flight_id=flight.id,
        stand_code=selected_stand["stand_code"],
        stand_type=selected_stand["stand_type"],
        allocation_status=allocation_status,
        occupancy_start=occupancy_start,
        occupancy_end=(
            flight.scheduled_departure + timedelta(minutes=15)
        )
    )

    db.add(allocation)
    db.commit()
    db.refresh(allocation)

    return allocation