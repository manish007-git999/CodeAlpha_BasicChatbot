"""Command-line interface for the CodeAlpha chatbot."""

from chatbot import get_response, handle_message


def run_chatbot() -> None:
    """Run an interactive chat session until the user exits."""
    print("CodeAlpha Chatbot")
    print("Try: hello, how are you, or bye.")
    print("Type 'bye' at any time to end the conversation.\n")

    while True:
        try:
            message = input("You: ")
        except (EOFError, KeyboardInterrupt):
            print("\nBot: Goodbye! Have a great day.")
            break

        result = handle_message(message)
        print(f"Bot: {result.message}")

        if result.should_exit:
            break


if __name__ == "__main__":
    run_chatbot()
