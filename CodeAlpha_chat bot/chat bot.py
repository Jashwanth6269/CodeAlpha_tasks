import random
from datetime import datetime

name = input("Enter your name: ")

jokes = [
    "Why do programmers prefer dark mode? Because light attracts bugs!",
    "Why was the computer cold? It left its Windows open!",
    "Why did the Python developer wear glasses? Because he couldn't C!",
    "Why do Java developers wear glasses? Because they don't C#!",
    "Why was the math book sad? Because it had too many problems.",
    "Why did the student eat his homework? Because the teacher said it was a piece of cake!",
    "Why can't a bicycle stand on its own? Because it's two-tired!",
    "What do you call a bear with no teeth? A gummy bear!",
    "Why did the scarecrow win an award? Because he was outstanding in his field!"
]

responses = [
    "I am fine . What can I help you with?",
    "Doing great!  How can I assist you today?",
    "I'm good . What would you like to know?"
]

print("\n Smart ChatBot")
print("Type 'help' to see commands")
print("Type 'bye' to exit\n")

while True:
    user = input(f"{name}: ").lower().strip()

    # Greetings
    if user in ["hi", "hii", "hello", "hey"]:
        print(f"Bot: Hello {name}! ")

    # How are you
    elif user in ["how are you", "how r u", "how are u"]:
        print("Bot:", random.choice(responses))

    # Time
    elif user == "time":
        print("Bot:", datetime.now().strftime("%H:%M:%S"))

    # Date
    elif user == "date":
        print("Bot:", datetime.now().strftime("%d-%m-%Y"))

    # Day
    elif user == "day":
        print("Bot:", datetime.now().strftime("%A"))

    # Joke
    elif user == "joke":
        print("Bot:", random.choice(jokes))

    # Calculator
    elif user == "calculator":
        try:
            num1 = float(input("First number: "))
            op = input("Operation (+, -, *, /): ")
            num2 = float(input("Second number: "))

            if op == "+":
                print("Bot: Result =", num1 + num2)
            elif op == "-":
                print("Bot: Result =", num1 - num2)
            elif op == "*":
                print("Bot: Result =", num1 * num2)
            elif op == "/":
                if num2 == 0:
                    print("Bot: Cannot divide by zero!")
                else:
                    print("Bot: Result =", num1 / num2)
            else:
                print("Bot: Invalid operation!")

        except ValueError:
            print("Bot: Please enter valid numbers!")

    # Help
    elif user == "help":
        print("""
Available Commands:
-------------------
hi / hello / hey
how are you
time
date
day
joke
calculator
about
bye
        """)

    # About
    elif user == "about":
        print("Bot: I am a Python ChatBot created using loops, conditions, modules, and functions.")

    # Exit
    elif user == "bye":
        print(f"Bot: Goodbye {name}! Have a great day! ")
        break

    # Unknown command
    else:
        print("Bot: Sorry, I don't understand. Type 'help' to see commands.")