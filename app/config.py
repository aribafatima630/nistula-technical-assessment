from dotenv import load_dotenv
import os

load_dotenv()

class Settings:
    APP_ENV = os.getenv("APP_ENV", "development")

    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")

    CLAUDE_MODEL = os.getenv(
        "CLAUDE_MODEL",
        "claude-sonnet-4-20250514"
    )

settings = Settings()