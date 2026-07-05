from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

    APP_NAME: str
    APP_VERSION: str
    ENVIRONMENT: str

    DATABASE_URL: str

    GROQ_API_KEY: str

    DEFAULT_MODEL: str
    STRONG_MODEL: str

    REPLAY_LLM: bool

    SEED_DIR: str

    PIPELINE_NOW: str

    MAX_COST_USD_PER_RECORD: float

    MAX_STEPS_PER_RECORD: int

    CASE_ID: str


@lru_cache
def get_settings():
    return Settings()


settings = get_settings()