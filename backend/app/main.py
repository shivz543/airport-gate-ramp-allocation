from fastapi import FastAPI

from backend.app.routers.flights import router as flights_router


app = FastAPI(
    title="Airport Gate & Ramp Bus Allocation"
)


app.include_router(flights_router)


@app.get("/")
def root():
    return {
        "message": "Airport Gate & Ramp Bus Allocation API is running"
    }