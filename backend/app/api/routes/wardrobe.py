from fastapi import APIRouter
from app.services.wardrobe_service import (
    add_item,
    get_user_wardrobe,
    increment_wear_count
)

router = APIRouter(prefix="/wardrobe", tags=["Wardrobe"])

@router.post("/add")
def add_wardrobe_item(item: dict):
    return add_item(item)

@router.get("/user/{email}")
def fetch_user_wardrobe(email: str):
    return get_user_wardrobe(email)

@router.put("/wear/{item_id}")
def mark_item_worn(item_id: str):
    return increment_wear_count(item_id)
