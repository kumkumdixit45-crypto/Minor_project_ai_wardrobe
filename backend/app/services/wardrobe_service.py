from app.models.wardrobe_model import WardrobeItemModel

# Temporary in-memory DB (replace with MongoDB later)
_WARDROBE_DB = []

def add_item(data: dict):
    item = WardrobeItemModel(**data)
    _WARDROBE_DB.append(item.dict())
    return {
        "message": "Item added to wardrobe",
        "item": item.dict()
    }

def get_user_wardrobe(user_email: str):
    return [
        item for item in _WARDROBE_DB
        if item["user_email"] == user_email
    ]

def increment_wear_count(item_id: str):
    for item in _WARDROBE_DB:
        if item.get("id") == item_id:
            item["wear_count"] += 1
            return item
    return {"error": "Item not found"}
