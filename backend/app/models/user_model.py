from pydantic import BaseModel, EmailStr, ConfigDict


class UserModel(BaseModel):
    id: str | None = None
    email: EmailStr
    name: str
    body_type: str | None = None
    skin_tone: str | None = None

    model_config = ConfigDict(from_attributes=True)
