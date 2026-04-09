import os

from dotenv import load_dotenv

load_dotenv()

class Settings:
    """Application settings loaded from environment variables."""

    @property
    def base_url(self) -> str:
        return os.environ.get("BASE_URL", "https://demo.ahmadwaqar.dev")

settings = Settings()


