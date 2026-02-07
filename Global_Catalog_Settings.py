from pydantic_settings import BaseSettings , SettingsConfigDict
from typing import List
from pathlib import Path

#BASE_DIR = Path(__file__).resolve().parent.parent


class GCSettings(BaseSettings):
    AD_GC_HOSTS: str
    AD_GC_PORT: int = 3268
    AD_USER: str
    AD_PASSWORD: str
    BASE_DN: str
    
    
    @property
    def gc_server_list(self) -> List[str]:
        
        return [s.strip() for s in self.AD_GC_HOSTS.split(",") if s.strip()]
    
    class Config:
        extra = "ignore"
       
        
    #model_config = SettingsConfigDict(
    #env_file=BASE_DIR / ".env",
    #env_file_encoding="utf-8",
    #extra="ignore"
   #)


gcSettings = GCSettings()
#print(gcSettings.AD_GC_HOSTS)


