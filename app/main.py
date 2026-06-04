from fastapi import FastAPI, HTTPException
from typing import List
from app.schemas import Aircraft, AircraftCreate
from uuid import uuid4

app = FastAPI(title="Военные самолёты API")

# Простая in-memory "БД"
db: List[Aircraft] = []

# Примеры
db.append(Aircraft(id=str(uuid4()), name="Су-57", country="Россия", role="Истребитель", year=2010))
db.append(Aircraft(id=str(uuid4()), name="F-22 Raptor", country="США", role="Истребитель", year=1997))


@app.get("/aircraft", response_model=List[Aircraft])
def list_aircraft():
    return db


@app.get("/aircraft/{aircraft_id}", response_model=Aircraft)
def get_aircraft(aircraft_id: str):
    for a in db:
        if a.id == aircraft_id:
            return a
    raise HTTPException(status_code=404, detail="Aircraft not found")


@app.post("/aircraft", response_model=Aircraft, status_code=201)
def create_aircraft(payload: AircraftCreate):
    aircraft = Aircraft(id=str(uuid4()), **payload.dict())
    db.append(aircraft)
    return aircraft


if __name__ == "__main__":
    import uvicorn
    import os

    port = int(os.getenv("PORT", 8000))
    uvicorn.run("app.main:app", host="0.0.0.0", port=port, reload=False)
