from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    DATABASE_URL:str
    JWT_SECRET_KEY:str
    JWT_ACCESS_TOKEN_EXPIRES:int
    JWT_REFRESH_TOKEN_EXPIRES:int
    JWT_ALGORITHM:str

    MINIO_BUCKET: str
    MINIO_ACCESS_KEY: str
    MINIO_SECRET_KEY: str
    MINIO_ENDPOINT: str
    MINIO_SECURE: bool

    class Config:
        env_file = ".env"

settings = Settings()