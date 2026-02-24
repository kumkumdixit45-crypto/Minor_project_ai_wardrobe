from fastapi import APIRouter
from app.services.ai_styling_service import recommend_outfit

router = APIRouter(prefix="/styling", tags=["Styling"])

@router.post("/recommend")
def recommend(payload: dict):
    return recommend_outfit(payload)
