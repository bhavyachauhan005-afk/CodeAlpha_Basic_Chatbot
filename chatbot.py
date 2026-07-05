print("=" * 50)
print("          BASIC CHATBOT")
print("=" * 50)
print("Hello! I am NovaBot.")
print("You can ask me simple questions.")
print("Type 'bye' anytime to exit.")

while True:
    user = input("\nYou: ").strip().lower()

    if user in ["hello", "hi", "hey"]:
        print("NovaBot: Hello! Nice to meet you.")

    elif user == "how are you":
        print("NovaBot: I'm doing great! Thanks for asking.")

    elif user in ["what is your name", "who are you"]:
        print("NovaBot: I am NovaBot, a simple rule-based chatbot built using Python.")

    elif user == "who created you":
        print("NovaBot: I was created by Bhavya Chauhan as part of the CodeAlpha Python Internship.")

    elif user == "what can you do":
        print("NovaBot: I can answer simple questions, greet you, and have a basic conversation.")

    elif user == "python":
        print("NovaBot: Python is a powerful and beginner-friendly programming language.")

    elif user == "internship":
        print("NovaBot: This chatbot was developed for the CodeAlpha Python Programming Internship.")

    elif user in ["thank you", "thanks"]:
        print("NovaBot: You're welcome! Happy to help.")

    elif user == "good morning":
        print("NovaBot: Good morning! Have a wonderful day.")

    elif user == "good afternoon":
        print("NovaBot: Good afternoon! Hope you're having a great day.")

    elif user == "good evening":
        print("NovaBot: Good evening! Hope your day went well.")

    elif user == "bye":
        print("NovaBot: Goodbye! Have a wonderful day.")
        break

    else:
        print("NovaBot: Sorry, I don't understand that.")
        print("NovaBot: Try asking things like:")
        print("         • hello")
        print("         • how are you")
        print("         • what is your name")
        print("         • who created you")
        print("         • what can you do")
        print("         • python")
        print("         • internship")
        print("         • thank you")
        print("         • bye")

print("\nChat ended successfully.")
print("Thank you for using NovaBot!")