"""Application configuration for the CodeAlpha chatbot."""

from dataclasses import dataclass
import os


@dataclass(frozen=True)
class Settings:
    """Validated runtime settings."""

    max_message_length: int = 500
    app_name: str = "CodeAlpha Chatbot"

    @classmethod
    def from_env(cls) -> "Settings":
        """Load settings from environment variables with safe defaults."""
        raw_limit = os.getenv("CHATBOT_MAX_MESSAGE_LENGTH", "500")
        try:
            limit = int(raw_limit)
        except ValueError:
            limit = 500

        # Avoid unusably small or excessively large input limits.
        limit = min(max(limit, 1), 10_000)
        return cls(max_message_length=limit)


settings = Settings.from_env()
