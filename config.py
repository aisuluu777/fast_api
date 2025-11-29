from fastapi_cloud_cli.config import Settings
from pydantic_settings import BaseSettings

class Settings(BaseSettings):

    DB_URL: str

    class Config:
        env_file = '.env'

settings = Settings()