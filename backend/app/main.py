from fastapi import FastAPI
from backend.app.routers.auth import router as auth_router
from backend.app.routers.flights import router as flights_router
from backend.app.routers.admin import router as admin_router

app = FastAPI(
    title="Airport Gate & Ramp Bus Allocation"
)


app.include_router(flights_router)
app.include_router(admin_router)
app.include_router(auth_router)

@app.get("/")
def root():
    return {
        "message": "Airport Gate & Ramp Bus Allocation API is running"
    }