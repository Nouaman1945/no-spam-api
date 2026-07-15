from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "No-Spam API"
    APP_VERSION: str = "0.1.0"
    APP_DESCRIPTION: str = "Temporary Email Shield API"

    API_PREFIX: str = "/api/v1"

    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True,
    )


settings = Settings()