from pydantic import BaseModel
from dotenv import load_dotenv
import os

load_dotenv()

class Settings(BaseModel):
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./db.sqlite3")
    SECRET_KEY: str = os.getenv("SECRET_KEY", "change-me")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "120"))
    FRONTEND_URL: str = os.getenv("FRONTEND_URL", "http://localhost:5173")
    FIREBASE_CREDENTIALS_JSON_PATH: str | None = os.getenv("FIREBASE_CREDENTIALS_JSON_PATH")

settings = Settings()
