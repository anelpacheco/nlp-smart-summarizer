from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env", 
        env_file_encoding="utf-8",
        extra="ignore"
    )

    APP_NAME: str = "NLP Summarizer"
    NLP_MODEL: str = "es_core_news_sm"
    DEFAULT_SUMMARY_RATIO: float = Field(0.3, ge=0.1, le=0.5)
    LOG_LEVEL: str = "INFO"

settings = Settings()