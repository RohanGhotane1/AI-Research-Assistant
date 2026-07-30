from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # Application
    APP_NAME: str
    VERSION: str
    LOG_LEVEL: str

    # LLM
    MODEL_NAME: str
    OLLAMA_BASE_URL: str

    # Embeddings
    EMBEDDING_MODEL: str

    # Storage
    CHROMA_DB_PATH: str
    UPLOAD_DIRECTORY: str

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True,
        extra="ignore",
    )


settings = Settings()
