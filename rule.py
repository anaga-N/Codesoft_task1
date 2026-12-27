# Simple rule-based chatbot
from datetime import datetime


def is_number(word):
    return word.lstrip("-").replace(".", "", 1).isdigit()


print("ChatBot: Hello! Type 'help' for options or 'bye' to exit.")
name = ""

while True:
    user = input("You: ").lower().strip()

    # Break the message into words
    words = user.replace("?", " ").replace("!", " ").replace(",", " ").replace(".", " ").split()

    # Parts used for maths, for example: what is 12 * 4
    parts = user.replace("?", " ").split()

    if user == "":
        print("ChatBot: Please type something.")

    elif "bye" in words or "exit" in words or "quit" in words:
        print("ChatBot: Goodbye! Have a nice day.")
        break

    elif user.startswith("my name is "):
        name = user[11:].strip(" .!").title()
        print("ChatBot: Nice to meet you,", name)

    elif "my name" in user:
        if name == "":
            print("ChatBot: I don't know your name yet.")
        else:
            print("ChatBot: Your name is", name)

    elif "how are you" in user:
        print("ChatBot: I am fine, thank you!")

    elif "your name" in user or "who are you" in user:
        print("ChatBot: My name is ChatBot.")

    elif "time" in words:
        print("ChatBot: The time is", datetime.now().strftime("%I:%M %p"))

    elif "date" in words or "today" in words:
        print("ChatBot: Today is", datetime.now().strftime("%A, %d %B %Y"))

    elif len(parts) >= 3 and is_number(parts[-3]) and parts[-2] in ["+", "-", "*", "/"] and is_number(parts[-1]):
        a = float(parts[-3])
        op = parts[-2]
        b = float(parts[-1])

        if op == "+":
            print("ChatBot: The answer is", a + b)
        elif op == "-":
            print("ChatBot: The answer is", a - b)
        elif op == "*":
            print("ChatBot: The answer is", a * b)
        elif b == 0:
            print("ChatBot: I can't divide by zero.")
        else:
            print("ChatBot: The answer is", a / b)

    elif "help" in words or "what can you do" in user:
        print("ChatBot: I can greet you, remember your name, tell the time and date,")
        print("         tell a joke and do maths (with spaces, like 12 * 4).")

    elif "joke" in words:
        print("ChatBot: Why was the computer cold? It left its Windows open.")

    elif "thanks" in words or "thank" in words:
        print("ChatBot: You're welcome!")

    elif "hi" in words or "hello" in words or "hey" in words:
        print("ChatBot: Hello! How can I help you?")

    else:
        print("ChatBot: Sorry, I don't understand. Type 'help'.")
