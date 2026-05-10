from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field

class Settings(BaseSettings):
    # Configuración de Pydantic para leer el archivo .env
    model_config = SettingsConfigDict(
        env_file=".env", 
        env_file_encoding="utf-8",
        extra="ignore"
    )

    # Definimos valores por defecto claros para que mypy sepa que no son obligatorios
    APP_NAME: str = "Smart NLP Summarizer"
    NLP_MODEL: str = "es_core_news_sm"
    DEFAULT_SUMMARY_RATIO: float = Field(default=0.3, ge=0.1, le=0.5)
    LOG_LEVEL: str = "INFO"

# Ahora mypy entenderá que Settings() es una llamada válida sin argumentos
settings = Settings()