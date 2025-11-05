from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        case_sensitive=False,
        env_file=".env",
    )

    bot_token: str
    weather_api_key: str


settings = Settings()

WEATHER_API_KEY = settings.weather_api_key