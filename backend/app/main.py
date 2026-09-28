from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.app.routers.auth import router as auth_router
from backend.app.routers.flights import router as flights_router
from backend.app.routers.admin import router as admin_router

app = FastAPI(
    title="Airport Gate & Ramp Bus Allocation"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(flights_router)
app.include_router(admin_router)
app.include_router(auth_router)

@app.get("/")
def root():
    return {
        "message": "Airport Gate & Ramp Bus Allocation API is running"
    }