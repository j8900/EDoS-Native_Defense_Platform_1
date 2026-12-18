from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import computed_field

class Settings(BaseSettings):
    # App Settings
    PROJECT_NAME: str = 'Project - API'
    API_V1_STR: str = '/api/v1'
    
    # Environment
    ENVIRONMENT: str = "development"

    # Database Settings
    DB_HOST: str = "localhost"
    DB_PORT: int = 5432
    DB_NAME: str = "db"
    DB_USER: str = "user"
    DB_PASSWORD: str = "your_db_password"

    @computed_field
    @property
    def DATABASE_URL(self) -> str:
        return f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"

    # JWT Settings
    SECRET_KEY: str = "your_jwt_secret_key"
    ACCESS_TOKEN_EXPIRES: int = 900
    REFRESH_TOKEN_EXPIRES: int = 2592000
    
    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()
