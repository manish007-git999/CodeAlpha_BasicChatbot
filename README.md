# CodeAlpha Basic Chatbot

A modular, rule-based command-line chatbot. This upgrade preserves the original
greeting, "how are you", goodbye, and fallback behavior while adding input
validation, safer message handling, clearer conversation flow, and automated tests.

## Features

- Recognizes `hello`, `hi`, and `hey` (case-insensitive).
- Responds to `how are you`.
- Ends the conversation on `bye`, `goodbye`, `exit`, or `quit`.
- Handles extra whitespace and trailing punctuation.
- Provides a helpful fallback for unsupported messages.
- Handles empty input, non-text input, and overlong messages safely.
- Exits gracefully on Ctrl+C or end-of-input (Ctrl+D / Ctrl+Z).
- Keeps conversation logic separate from the command-line interface.

## Requirements

- Python 3.10+
- Runtime: Python standard library only
- Tests: `pytest`

## Project structure

```text
CodeAlpha_BasicChatbot/
├── chatbot.py
├── config.py
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── tests/
    └── test_chatbot.py
```

## Setup

Create and activate a virtual environment.

**Windows PowerShell**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Windows CMD**
```bat
python -m venv .venv
.venv\Scripts\activate.bat
```

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the test dependency:
```bash
python -m pip install -r requirements.txt
```

## Run

```bash
python main.py
```

Example:
```text
CodeAlpha Chatbot
Try: hello, how are you, or bye.

You: hello
Bot: Hi!
You: how are you?
Bot: I'm fine, thanks!
You: bye
Bot: Goodbye!
```

## Run tests

```bash
python -m pytest -v
```

## Reusable chatbot functions

- `normalize_message(message)`: standardizes casing, whitespace, and trailing punctuation.
- `handle_message(message)`: validates input and returns a `ChatResult` containing the reply and an exit flag.
- `get_response(message)`: compatibility helper that returns only response text, preserving the original public function.
- `is_exit_command(message)`: checks whether a message is a supported conversation-ending command.
- `run_chatbot()`: owns terminal input/output and the interactive loop.

Example from another Python module:
```python
from chatbot import handle_message

result = handle_message("hello")
print(result.message)
if result.should_exit:
    print("Conversation ended.")
```

## Configuration

The optional environment variable `CHATBOT_MAX_MESSAGE_LENGTH` controls the
maximum accepted message length. It defaults to `500`; invalid values fall
back to the default, and values are bounded between 1 and 10,000.

**Windows PowerShell**
```powershell
$env:CHATBOT_MAX_MESSAGE_LENGTH = "1000"
```

**macOS / Linux**
```bash
export CHATBOT_MAX_MESSAGE_LENGTH=1000
```

No API keys, credentials, database, or external services are required.

## Design notes and assumptions

- This remains a deterministic rule-based chatbot; it does not use an AI model or external API.
- Existing intents and the `get_response()` entry point are retained.
- Responses are made slightly more conversational, while command meanings stay the same.
- Matching is case-insensitive and tolerant of repeated whitespace and trailing punctuation.
- The default input limit is 500 characters to avoid unexpectedly large input.
- There is no persistent user data, so no database or personal-data storage is introduced.

## Security and maintenance

- Input is type-checked and length-limited before processing.
- No user input is executed, evaluated, or interpolated into commands.
- Runtime dependencies are limited to the Python standard library.
- Conversation rules are centralized in `chatbot.py`; runtime settings are in `config.py`;
  terminal interaction is in `main.py`.
