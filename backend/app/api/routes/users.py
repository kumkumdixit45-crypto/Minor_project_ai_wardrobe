from fastapi import APIRouter, Depends
from app.services.user_service import (
    create_user,
    get_user_by_email
)
from app.core.dependencies import get_current_user

router = APIRouter(prefix="/users", tags=["Users"])

@router.post("/register")
def register_user(user: dict):
    return create_user(user)

@router.get("/me")
def get_me(current_user: dict = Depends(get_current_user)):
    return current_user

@router.get("/{email}")
def fetch_user(email: str):
    return get_user_by_email(email)
