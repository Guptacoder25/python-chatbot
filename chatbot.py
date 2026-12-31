def get_response(message):
    message = message.strip().lower()

    if message in ("hello", "hi", "hey"):
        return "Hi! How can I help you?"
    elif message == "how are you":
        return "I'm fine, thanks for asking!"
    elif message in ("what is your name", "your name"):
        return "I am Python Bot, a simple rule-based chatbot."
    elif message in ("help", "what can you do"):
        return "You can greet me, ask how I am, ask my name, or say bye."
    elif message in ("bye", "exit", "quit"):
        return "Goodbye! Have a great day."
    else:
        return "Sorry, I don't understand that. Type 'help' to see what I can answer."


def run_chatbot():
    print("=== BASIC PYTHON CHATBOT ===")
    print("Type 'help' for options or 'bye' to end the chat.")

    while True:
        user_message = input("You: ")
        reply = get_response(user_message)
        print("Bot:", reply)

        if user_message.strip().lower() in ("bye", "exit", "quit"):
            break


if __name__ == "__main__":
    run_chatbot()
