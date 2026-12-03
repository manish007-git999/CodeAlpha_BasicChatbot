"""Conversation and business logic for the rule-based chatbot."""

from dataclasses import dataclass
import string

from config import settings


GREETING_COMMANDS = frozenset({"hello", "hi", "hey"})
GOODBYE_COMMANDS = frozenset({"bye", "goodbye", "exit", "quit"})
HOW_ARE_YOU_COMMANDS = frozenset({"how are you"})

GREETING_RESPONSE = "Hi!"
HOW_ARE_YOU_RESPONSE = "I'm fine, thanks!"
GOODBYE_RESPONSE = "Goodbye!"
FALLBACK_RESPONSE = "Sorry, I don't understand that message."
EMPTY_RESPONSE = "Please enter a message."
INVALID_RESPONSE = "Please enter a valid text message."
TOO_LONG_RESPONSE = (
    f"Your message is too long. Please keep it under "
    f"{settings.max_message_length + 1} characters."
)


@dataclass(frozen=True)
class ChatResult:
    """A chatbot reply and whether the conversation should end."""

    message: str
    should_exit: bool = False


def normalize_message(message: str) -> str:
    """Normalize whitespace, casing, and harmless trailing punctuation."""
    normalized = " ".join(message.strip().casefold().split())
    return normalized.rstrip(string.punctuation + " ")


def is_exit_command(message: str) -> bool:
    """Return True when the user entered a supported exit command."""
    if not isinstance(message, str):
        return False
    return normalize_message(message) in GOODBYE_COMMANDS


def handle_message(message: str) -> ChatResult:
    """Validate and process one user message."""
    if not isinstance(message, str):
        return ChatResult(INVALID_RESPONSE)

    if len(message) > settings.max_message_length:
        return ChatResult(TOO_LONG_RESPONSE)

    normalized = normalize_message(message)

    if not normalized:
        return ChatResult(EMPTY_RESPONSE)
    if normalized in GREETING_COMMANDS:
        return ChatResult(GREETING_RESPONSE)
    if normalized in HOW_ARE_YOU_COMMANDS:
        return ChatResult(HOW_ARE_YOU_RESPONSE)
    if normalized in GOODBYE_COMMANDS:
        return ChatResult(GOODBYE_RESPONSE, should_exit=True)

    return ChatResult(FALLBACK_RESPONSE)


def get_response(message: str) -> str:
    """Compatibility helper: return only the response text."""
    return handle_message(message).message
