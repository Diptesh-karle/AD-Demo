from pydantic_settings import BaseSettings , SettingsConfigDict
from typing import List
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

class AppSettings(BaseSettings):
    SECRET_KEY: str
    SESSION_EXPIRE_MINUTES: int
    ADMIN_USERNAME: str
    ADMIN_PASSWORD: str

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )
appSettings = AppSettings()
print(appSettings.ADMIN_USERNAME)