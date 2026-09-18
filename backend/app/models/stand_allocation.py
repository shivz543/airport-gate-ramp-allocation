from datetime import datetime

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from backend.app.db.database import Base


class StandAllocation(Base):
    __tablename__ = "stand_allocations"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    flight_id: Mapped[int] = mapped_column(
        ForeignKey("flights.id"),
        nullable=False
    )

    stand_code: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    stand_type: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    allocation_status: Mapped[str] = mapped_column(
        String(30),
        nullable=False
    )

    occupancy_start: Mapped[datetime] = mapped_column(
        nullable=False
    )

    occupancy_end: Mapped[datetime] = mapped_column(
        nullable=False
    )