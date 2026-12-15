from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str
    secret_key: str
    algorithm: str
    upload_dir: str = "uploads"
    max_file_size: int = 10 * 1024 * 1024  # 10 MB in bytes

    model_config = SettingsConfigDict(
        env_file="app/.env",
        case_sensitive=False,
    )


settings = Settings()