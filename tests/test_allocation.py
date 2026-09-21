from datetime import datetime, timedelta
from types import SimpleNamespace
from backend.app.services.allocation import (
    calculate_occupancy_window,
    calculate_bus_usage_window,
    calculate_buses_required,
    get_aircraft_category,
    is_stand_compatible,
    is_immigration_compatible,
    select_stand,
)


def test_calculate_occupancy_window():
    arrival = datetime(2026, 9, 20, 10, 0)
    departure = datetime(2026, 9, 20, 11, 0)

    start, end = calculate_occupancy_window(arrival, departure)

    assert start == datetime(2026, 9, 20, 9, 45)
    assert end == datetime(2026, 9, 20, 11, 15)


def test_calculate_bus_usage_window():
    arrival = datetime(2026, 9, 20, 10, 0)
    departure = datetime(2026, 9, 20, 11, 0)

    start, end = calculate_bus_usage_window(arrival, departure)

    assert start == datetime(2026, 9, 20, 10, 10)
    assert end == datetime(2026, 9, 20, 10, 50)


def test_calculate_buses_required():
    assert calculate_buses_required(60) == 1
    assert calculate_buses_required(61) == 2
    assert calculate_buses_required(120) == 2
    assert calculate_buses_required(121) == 3


def test_get_aircraft_category():
    assert get_aircraft_category("ABC123N") == "N"
    assert get_aircraft_category("XYZ456W") == "W"


def test_stand_compatibility():
    assert is_stand_compatible("N", "N") is True
    assert is_stand_compatible("W", "W") is True
    assert is_stand_compatible("N", "N,W") is True
    assert is_stand_compatible("W", "N,W") is True
    assert is_stand_compatible("W", "N") is False


def test_immigration_compatibility():
    assert is_immigration_compatible("Domestic", False) is True
    assert is_immigration_compatible("International", True) is True
    assert is_immigration_compatible("International", False) is False

def test_select_stand_when_contact_gate_is_available():
    arrival = datetime(2026, 9, 20, 10, 0)
    departure = datetime(2026, 9, 20, 11, 0)

    occupancy_start, occupancy_end = calculate_occupancy_window(
        arrival,
        departure,
    )

    contact_gate = SimpleNamespace(
        gate_code="CG01",
        aircraft_compatibility="N",
        immigration_available=False,
    )

    remote_stand = SimpleNamespace(
        stand_code="RS01",
        aircraft_compatibility="N,W",
        immigration_available=True,
    )

    selected = select_stand(
        aircraft_category="N",
        flight_type="Domestic",
        occupancy_start=occupancy_start,
        occupancy_end=occupancy_end,
        scheduled_arrival=arrival,
        scheduled_departure=departure,
        contact_gates=[contact_gate],
        remote_stands=[remote_stand],
        existing_allocations=[],
    )

    assert selected is not None
    assert selected["stand_code"] == "CG01"
    assert selected["stand_type"] == "Contact Gate"
    assert selected["available_at"] == occupancy_start
    assert selected["waiting_minutes"] == 0
    assert selected["waiting_time"] == "0 minutes"

def test_select_stand_when_contact_gate_becomes_available_later():
    arrival = datetime(2026, 9, 20, 10, 0)
    departure = datetime(2026, 9, 20, 11, 0)

    occupancy_start, occupancy_end = calculate_occupancy_window(
        arrival,
        departure,
    )

    contact_gate = SimpleNamespace(
        gate_code="CG01",
        aircraft_compatibility="N",
        immigration_available=False,
    )

    remote_stand = SimpleNamespace(
        stand_code="RS01",
        aircraft_compatibility="N,W",
        immigration_available=True,
    )

    existing_contact_allocation = SimpleNamespace(
        stand_code="CG01",
        occupancy_start=datetime(2026, 9, 20, 9, 30),
        occupancy_end=datetime(2026, 9, 20, 10, 15),
    )

    existing_remote_allocation = SimpleNamespace(
        stand_code="RS01",
        occupancy_start=datetime(2026, 9, 20, 9, 30),
        occupancy_end=datetime(2026, 9, 20, 10, 20),
    )

    selected = select_stand(
        aircraft_category="N",
        flight_type="Domestic",
        occupancy_start=occupancy_start,
        occupancy_end=occupancy_end,
        scheduled_arrival=arrival,
        scheduled_departure=departure,
        contact_gates=[contact_gate],
        remote_stands=[remote_stand],
        existing_allocations=[existing_contact_allocation, existing_remote_allocation],
    )

    assert selected is not None
    assert selected["stand_code"] == "CG01"
    assert selected["stand_type"] == "Contact Gate"
    assert selected["available_at"] == datetime(2026, 9, 20, 10, 15)
    assert selected["waiting_minutes"] == 15
    assert selected["waiting_time"] == "15 minutes"

def test_select_stand_when_stand_available_after_departure():
    arrival = datetime(2026, 9, 20, 10, 0)
    departure = datetime(2026, 9, 20, 11, 0)

    occupancy_start, occupancy_end = calculate_occupancy_window(
        arrival,
        departure,
    )

    contact_gate = SimpleNamespace(
        gate_code="CG01",
        aircraft_compatibility="N",
        immigration_available=False,
    )

    existing_allocation = SimpleNamespace(
        stand_code="CG01",
        occupancy_start=datetime(2026, 9, 20, 9, 30),
        occupancy_end=datetime(2026, 9, 20, 11, 30),
    )

    selected = select_stand(
        aircraft_category="N",
        flight_type="Domestic",
        occupancy_start=occupancy_start,
        occupancy_end=occupancy_end,
        scheduled_arrival=arrival,
        scheduled_departure=departure,
        contact_gates=[contact_gate],
        remote_stands=[],
        existing_allocations=[existing_allocation],
    )

    assert selected is None

def test_select_stand_prefers_contact_gate_when_availability_is_same():
    arrival = datetime(2026, 9, 20, 10, 0)
    departure = datetime(2026, 9, 20, 11, 0)

    occupancy_start, occupancy_end = calculate_occupancy_window(
        arrival,
        departure,
    )

    contact_gate = SimpleNamespace(
        gate_code="CG01",
        aircraft_compatibility="N",
        immigration_available=False,
    )

    remote_stand = SimpleNamespace(
        stand_code="RS01",
        aircraft_compatibility="N,W",
        immigration_available=True,
    )

    selected = select_stand(
        aircraft_category="N",
        flight_type="Domestic",
        occupancy_start=occupancy_start,
        occupancy_end=occupancy_end,
        scheduled_arrival=arrival,
        scheduled_departure=departure,
        contact_gates=[contact_gate],
        remote_stands=[remote_stand],
        existing_allocations=[],
    )

    assert selected is not None
    assert selected["stand_code"] == "CG01"
    assert selected["stand_type"] == "Contact Gate"