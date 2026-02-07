from pydantic_settings import BaseSettings , SettingsConfigDict
from typing import List
from pathlib import Path

#BASE_DIR = Path(__file__).resolve().parent.parent

class DCSettings(BaseSettings):
    AD_DC_HOST: str
    AD_DC_PORT: int = 389

    class Config:
        extra = "ignore"

    #model_config = SettingsConfigDict(
        #env_file=BASE_DIR / ".env",
        #env_file_encoding="utf-8",
        #extra="ignore",
    #)
dcSettings = DCSettings()
#print(dcSettings.AD_DC_HOST)