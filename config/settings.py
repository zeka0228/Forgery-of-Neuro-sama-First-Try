import os
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    # Ollama
    ollama_host: str = "http://localhost:11434"
    ollama_model: str = "gemma4:26b-a4b"

    # TTS
    tts_voice: str = "ko-KR-SunHiNeural"

    # Gmail
    gmail_sender: str = ""
    gmail_credentials_path: str = os.path.join(
        os.path.dirname(__file__), "credentials.json"
    )
    gmail_token_path: str = os.path.join(
        os.path.dirname(__file__), "token.json"
    )

    # API fallback
    anthropic_api_key: str = ""

    # Web UI
    web_host: str = "127.0.0.1"
    web_port: int = 7860

    # Memory tracking
    vram_warn_threshold_mb: int = 14000
    ram_warn_threshold_mb: int = 56000


settings = Settings()
