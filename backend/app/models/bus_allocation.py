from datetime import datetime

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column

from backend.app.db.database import Base


class BusAllocation(Base):
    __tablename__ = "bus_allocations"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True
    )

    flight_id: Mapped[int] = mapped_column(
        ForeignKey("flights.id"),
        nullable=False
    )

    bus_id: Mapped[str] = mapped_column(
        String(20),
        nullable=False
    )

    usage_start: Mapped[datetime] = mapped_column(
        nullable=False
    )

    usage_end: Mapped[datetime] = mapped_column(
        nullable=False
    )