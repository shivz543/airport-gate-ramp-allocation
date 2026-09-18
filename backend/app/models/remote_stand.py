from sqlalchemy import Boolean, String
from sqlalchemy.orm import Mapped, mapped_column

from backend.app.db.database import Base


class RemoteStand(Base):
    __tablename__ = "remote_stands"

    stand_code: Mapped[str] = mapped_column(String(20), primary_key=True)

    aircraft_compatibility: Mapped[str] = mapped_column(
        String(3),
        nullable=False
    )

    immigration_available: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False
    )

    active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True
    )