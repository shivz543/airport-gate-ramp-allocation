from datetime import datetime

from pydantic import BaseModel, Field, field_validator


class FlightCreate(BaseModel):
    flight_number: str = Field(min_length=1, max_length=20)

    aircraft_code: str = Field(min_length=2, max_length=50)

    scheduled_arrival: datetime

    scheduled_departure: datetime

    passenger_count: int = Field(ge=0)

    flight_type: str

    @field_validator("aircraft_code")
    @classmethod
    def validate_aircraft_code(cls, value: str) -> str:
        if value[-1].upper() not in {"N", "W"}:
            raise ValueError("Aircraft code must end with N or W")
        return value

    @field_validator("flight_type")
    @classmethod
    def validate_flight_type(cls, value: str) -> str:
        if value not in {"Domestic", "International"}:
            raise ValueError(
                "Flight type must be Domestic or International"
            )
        return value

    @field_validator("scheduled_departure")
    @classmethod
    def validate_departure(
        cls,
        value: datetime,
        info
    ) -> datetime:
        arrival = info.data.get("scheduled_arrival")

        if arrival and value <= arrival:
            raise ValueError(
                "Scheduled departure must be after scheduled arrival"
            )

        return value
class FlightResponse(BaseModel):
    id: int
    flight_number: str
    aircraft_code: str
    scheduled_arrival: datetime
    scheduled_departure: datetime
    passenger_count: int
    flight_type: str

    model_config = {
        "from_attributes": True
    }