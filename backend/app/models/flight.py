from datetime import datetime

from sqlalchemy import CheckConstraint, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from backend.app.db.database import Base


class Flight(Base):
    __tablename__ = "flights"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    flight_number: Mapped[str] = mapped_column(String(20), nullable=False)

    aircraft_code: Mapped[str] = mapped_column(String(50), nullable=False)

    scheduled_arrival: Mapped[datetime] = mapped_column(nullable=False)

    scheduled_departure: Mapped[datetime] = mapped_column(nullable=False)

    passenger_count: Mapped[int] = mapped_column(Integer, nullable=False)

    flight_type: Mapped[str] = mapped_column(String(20), nullable=False)

    __table_args__ = (
        CheckConstraint(
            "passenger_count >= 0",
            name="check_passenger_count_non_negative",
        ),
        CheckConstraint(
            "scheduled_departure > scheduled_arrival",
            name="check_departure_after_arrival",
        ),
        CheckConstraint(
            "flight_type IN ('Domestic', 'International')",
            name="check_valid_flight_type",
        ),
    )