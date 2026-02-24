from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "AI Fashion Platform"
    ENV: str = "development"
    SECRET_KEY: str = "supersecret"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    MONGO_URI: str = "mongodb://localhost:27017"
    POSTGRES_URI: str = "postgresql://user:password@localhost:5432/fashion"
    REDIS_URI: str = "redis://localhost:6379"

    class Config:
        env_file = ".env"

settings = Settings()
