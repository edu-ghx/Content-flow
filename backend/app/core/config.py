from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "ContentFlow API"
    APP_VERSION: str = "0.1.0"

    MYSQL_HOST: str = "127.0.0.1"
    MYSQL_PORT: int = 3306
    MYSQL_USER: str = "root"
    MYSQL_PASSWORD: str = "root"
    MYSQL_DATABASE: str = "content_flow"

    AI_API_KEY: str = ""
    AI_BASE_URL: str = ""
    AI_MODEL: str = "deepseek-chat"
    AI_ENABLE: bool = False

    @property
    def database_url(self) -> str:
        return (
            f"mysql+pymysql://{self.MYSQL_USER}:{self.MYSQL_PASSWORD}"
            f"@{self.MYSQL_HOST}:{self.MYSQL_PORT}/{self.MYSQL_DATABASE}"
            f"?charset=utf8mb4"
        )

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()