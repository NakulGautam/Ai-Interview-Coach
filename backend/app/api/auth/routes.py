from fastapi import APIRouter
from fastapi import status
from fastapi import Depends
from fastapi import HTTPException
from app.api.dependencies import get_current_user
from app.models.user import User

from sqlalchemy.orm import Session

from app.core.database import get_db

from app.schemas.auth import (
    RegisterRequest,
    LoginRequest,
    TokenResponse
)

from app.services.auth_service import (
    register_user,
    login_user
)

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)


@router.post("/register",status_code=status.HTTP_201_CREATED)
def register(
    payload: RegisterRequest,
    db: Session = Depends(get_db)
):
    try:
        user = register_user(
            db,
            payload.name,
            payload.email,
            payload.password
        )

        return {
            "message": "User created",
            "user_id": str(user.id)
        }

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.post(
    "/login",
    response_model=TokenResponse
)
def login(
    payload: LoginRequest,
    db: Session = Depends(get_db)
):
    try:
        token = login_user(
            db,
            payload.email,
            payload.password
        )

        return {
            "access_token": token,
            "token_type": "bearer"
        }

    except ValueError as e:
        raise HTTPException(
            status_code=401,
            detail=str(e)
        )


@router.get("/me")

def get_me(
        current_user: User = Depends(get_current_user)
    ):
        return {
            "id": str(current_user.id),
            "name": current_user.name,
            "email": current_user.email
        }       