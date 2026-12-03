"""Regression tests for the original public API and response text."""

import pytest
from main import get_response


@pytest.mark.parametrize("message", ["hello", "HELLO", " hi ", "Hey"])
def test_original_greeting_contract(message):
    assert get_response(message) == "Hi!"


@pytest.mark.parametrize("message", ["how are you", "How are you?"])
def test_original_how_are_you_contract(message):
    assert get_response(message) == "I'm fine, thanks!"


@pytest.mark.parametrize("message", ["bye", "GOODBYE", " exit "])
def test_original_goodbye_contract(message):
    assert get_response(message) == "Goodbye!"


def test_original_fallback_contract():
    assert get_response("tell me a joke") == "Sorry, I don't understand that message."
