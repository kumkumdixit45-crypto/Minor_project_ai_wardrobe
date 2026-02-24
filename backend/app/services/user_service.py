from app.models.user_model import UserModel

# TEMP in-memory store (replaced by MongoDB later)
_FAKE_USERS_DB = []

def create_user(data: dict):
    user = UserModel(**data)
    _FAKE_USERS_DB.append(user.dict())
    return {
        "message": "User created successfully",
        "user": user.dict()
    }

def get_user_by_email(email: str):
    for user in _FAKE_USERS_DB:
        if user["email"] == email:
            return user
    return {"error": "User not found"}
