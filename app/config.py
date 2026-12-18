from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = "development"
    app_secret_key: str = "development-only-change-me"
    database_url: str = "sqlite:///./instapilot.db"
    redis_url: str = "redis://localhost:6379/0"
    timezone: str = "Asia/Kolkata"
    daily_reel_target: int = 6
    publish_interval_hours: int = 4
    meta_access_token: str = ""
    meta_ig_user_id: str = ""
    meta_graph_api_version: str = "vXX.X"
    llm_provider: str = "mock"
    llm_api_key: str = ""
    image_provider: str = "mock"
    image_api_key: str = ""
    public_media_base_url: str = ""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
