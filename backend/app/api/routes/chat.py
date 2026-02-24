from fastapi import APIRouter
from app.services.chat_service import generate_stylist_reply

router = APIRouter(prefix="/chat", tags=["Chat"])

@router.post("/")
def chat(payload: dict):
    message = payload.get("message", "")
    context = payload.get("context", {})
    reply = generate_stylist_reply(message, context)

    return {
        "message": message,
        "reply": reply
    }
