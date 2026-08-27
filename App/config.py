
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    # Market data provider
    alpha_vantage_api_key: str

    # PostgreSQL
    database_host: str = "localhost"
    database_port: int = 5432
    database_name: str = "stock_database"
    database_user: str = "postgres"
    database_password: str

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )


settings = Settings()
