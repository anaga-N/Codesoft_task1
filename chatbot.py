# Simple rule-based chatbot
from datetime import datetime, timedelta, timezone

INDIA = timezone(timedelta(hours=5, minutes=30))


def is_number(word):
    return word.lstrip("-").replace(".", "", 1).isdigit()


def reply(message, memory):
    """Return the chatbot's answer to one message."""
    user = message.lower().strip()

    # Break the message into words
    words = user.replace("?", " ").replace("!", " ").replace(",", " ").replace(".", " ").split()

    # Parts used for maths, for example: what is 12 * 4
    parts = user.replace("?", " ").split()

    if user == "":
        return "Please type something."

    elif "bye" in words or "exit" in words or "quit" in words:
        return "Goodbye! Have a nice day."

    elif user.startswith("my name is "):
        memory["name"] = user[11:].strip(" .!").title()
        return "Nice to meet you, " + memory["name"]

    elif "my name" in user:
        if memory.get("name", "") == "":
            return "I don't know your name yet."
        else:
            return "Your name is " + memory["name"]

    elif "how are you" in user:
        return "I am fine, thank you!"

    elif "your name" in user or "who are you" in user:
        return "My name is ChatBot."

    elif "time" in words:
        return "The time is " + ( datetime.now(INDIA).strftime("%I:%M %p"))

    elif "date" in words or "today" in words:
        return "Today is " + ( datetime.now(INDIA).strftime("%A, %d %B %Y"))

    elif len(parts) >= 3 and is_number(parts[-3]) and parts[-2] in ["+", "-", "*", "/"] and is_number(parts[-1]):
        a = float(parts[-3])
        op = parts[-2]
        b = float(parts[-1])

        if op == "+":
            return "The answer is " + str( a + b)
        elif op == "-":
            return "The answer is " + str( a - b)
        elif op == "*":
            return "The answer is " + str( a * b)
        elif b == 0:
            return "I can't divide by zero."
        else:
            return "The answer is " + str( a / b)

    elif "help" in words or "what can you do" in user:
        return ("I can greet you, remember your name, tell the time and date, "
                "tell a joke and do maths (with spaces, like 12 * 4).")

    elif "joke" in words:
        return "Why was the computer cold? It left its Windows open."

    elif "thanks" in words or "thank" in words:
        return "You're welcome!"

    elif "hi" in words or "hello" in words or "hey" in words:
        return "Hello! How can I help you?"

    else:
        return "Sorry, I don't understand. Type 'help'."


def main():
    memory = {}
    print("ChatBot: Hello! Type 'help' for options or 'bye' to exit.")
    while True:
        message = input("You: ")
        print("ChatBot:", reply(message, memory))
        words = message.lower().replace("!", " ").replace(".", " ").split()
        if "bye" in words or "exit" in words or "quit" in words:
            break


if __name__ == "__main__":
    main()
