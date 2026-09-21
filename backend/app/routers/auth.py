from fastapi import APIRouter, HTTPException, status

from backend.app.schemas.auth import LoginRequest, TokenResponse
from backend.app.services.auth import (
    authenticate_admin,
    create_access_token,
)


router = APIRouter(prefix="/api/auth", tags=["Authentication"])


@router.post("/login", response_model=TokenResponse)
def login(request: LoginRequest):
    if not authenticate_admin(request.username, request.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password",
        )

    access_token = create_access_token(request.username)

    return {
        "access_token": access_token,
        "token_type": "bearer",
    }