from sqlalchemy import Boolean, Integer
from sqlalchemy.orm import Mapped, mapped_column

from backend.app.db.database import Base


class Bus(Base):
    __tablename__ = "buses"

    bus_id: Mapped[str] = mapped_column(
        primary_key=True
    )

    capacity: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True
    )