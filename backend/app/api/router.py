from fastapi import APIRouter
from app.api.routes import users, wardrobe, styling, sustainability, chat

api_router = APIRouter(prefix="/api")

api_router.include_router(users.router)
api_router.include_router(wardrobe.router)
api_router.include_router(styling.router)
api_router.include_router(sustainability.router)
api_router.include_router(chat.router)
