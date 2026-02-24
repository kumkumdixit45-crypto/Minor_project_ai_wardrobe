from fastapi import APIRouter
from app.services.sustainability_service import (
    generate_sustainability_report,
    get_user_analytics
)

router = APIRouter(prefix="/sustainability", tags=["Sustainability"])

@router.post("/analyze")
def analyze_item(data: dict):
    return generate_sustainability_report(data)

@router.get("/user/{email}")
def user_analytics(email: str):
    return get_user_analytics(email)
