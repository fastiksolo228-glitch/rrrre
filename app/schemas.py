from pydantic import BaseModel


class AircraftBase(BaseModel):
    name: str
    country: str
    role: str
    year: int


class AircraftCreate(AircraftBase):
    pass


class Aircraft(AircraftBase):
    id: str
