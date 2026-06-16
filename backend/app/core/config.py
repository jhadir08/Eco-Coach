from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "EcoLens"
    app_env: str = "development"
    api_host: str = "127.0.0.1"
    api_port: int = 8000
    database_url: str = "postgresql+psycopg://ecolens:ecolens@localhost:5432/ecolens"
    vector_store_path: str = "data/knowledge_base/chroma"
    llm_api_key: str = ""
    model_registry_path: str = "models"

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()
