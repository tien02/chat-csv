from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    APP_NAME: str = "Hermes AI Assistant"
    DEBUG: bool = False

    OLLAMA_MODEL: str = "qwen2.5-coder:14b"
    OLLAMA_BASE_URL: str = "http://ollama:11434"
    CHAT_APP_PORT: int = 8080

    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "case_sensitive": False,
    }


settings = Settings()
