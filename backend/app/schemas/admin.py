from pydantic import BaseModel, Field


class ContactGateCreate(BaseModel):
    gate_code: str = Field(min_length=1, max_length=20)
    aircraft_compatibility: str
    immigration_available: bool
    active: bool = True


class ContactGateUpdate(BaseModel):
    aircraft_compatibility: str | None = None
    immigration_available: bool | None = None
    active: bool | None = None


class RemoteStandCreate(BaseModel):
    stand_code: str = Field(min_length=1, max_length=20)
    aircraft_compatibility: str
    immigration_available: bool
    active: bool = True


class RemoteStandUpdate(BaseModel):
    aircraft_compatibility: str | None = None
    immigration_available: bool | None = None
    active: bool | None = None


class BusCreate(BaseModel):
    bus_id: str = Field(min_length=1, max_length=20)
    capacity: int = Field(gt=0)
    active: bool = True


class BusUpdate(BaseModel):
    capacity: int | None = Field(default=None, gt=0)
    active: bool | None = None