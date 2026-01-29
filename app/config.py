from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    # Supabase
    supabase_url: str
    supabase_key: str
    supabase_host: str
    supabase_password: str
    
    # Google Gemini
    google_api_key: str
    
    # Redis (optional)
    redis_url: str = "redis://localhost:6379"
    
    # Environment
    environment: str = "development"
    
    # App
    app_name: str = "MwanachuoCopilot RAG Service"
    app_version: str = "1.0.0"
    
    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    return Settings()
