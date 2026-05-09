from pydantic_settings import BaseSettings
from pydantic import Field

class Settings(BaseSettings):
    APP_NAME: str = "Smart NLP Summarizer"
    NLP_MODEL: str = "es_core_news_sm"
    DEFAULT_SUMMARY_RATIO: float = Field(0.3, ge=0.1, le=0.5)
    
    class Config:
        env_file = ".env"

settings = Settings()