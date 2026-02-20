from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    model_config = {"env_prefix": "KANINU_"}

    database_url: str = "postgresql+asyncpg://kaninu:kaninu_dev@localhost:5433/kaninu"
    openai_api_key: str = ""
    environment: str = "development"
    debug: bool = True


settings = Settings()
