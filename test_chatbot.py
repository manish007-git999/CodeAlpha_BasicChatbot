"""Tests for chatbot validation, commands, and conversation flow."""

import pytest

from chatbot import (
    EMPTY_RESPONSE,
    FALLBACK_RESPONSE,
    GOODBYE_RESPONSE,
    GREETING_RESPONSE,
    HOW_ARE_YOU_RESPONSE,
    INVALID_RESPONSE,
    TOO_LONG_RESPONSE,
    get_response,
    handle_message,
    is_exit_command,
)


@pytest.mark.parametrize("message", ["hello", "HELLO", " hi ", "Hey", "hello!!!"])
def test_greeting_responses(message):
    assert get_response(message) == GREETING_RESPONSE


@pytest.mark.parametrize("message", ["how are you", "How are you?", " HOW   ARE YOU "])
def test_how_are_you_response(message):
    assert get_response(message) == HOW_ARE_YOU_RESPONSE


@pytest.mark.parametrize("message", ["bye", "GOODBYE", " exit ", "quit.", "bye!!!"])
def test_goodbye_response_and_exit_flag(message):
    result = handle_message(message)
    assert result.message == GOODBYE_RESPONSE
    assert result.should_exit is True


def test_unknown_message_has_fallback():
    assert get_response("tell me a joke") == FALLBACK_RESPONSE


@pytest.mark.parametrize("message", ["", "   ", "\n\t"])
def test_empty_message_is_handled(message):
    assert get_response(message) == EMPTY_RESPONSE


@pytest.mark.parametrize("message", [None, 123, ["hello"]])
def test_non_string_message_is_rejected(message):
    assert get_response(message) == INVALID_RESPONSE


def test_message_over_limit_is_rejected():
    result = handle_message("x" * 501)
    assert result.message == TOO_LONG_RESPONSE
    assert result.should_exit is False


@pytest.mark.parametrize("message", ["bye", " GOODBYE ", "exit!"])
def test_exit_command_detection(message):
    assert is_exit_command(message)


@pytest.mark.parametrize("message", ["hello", "good morning", None])
def test_non_exit_command_detection(message):
    assert not is_exit_command(message)
