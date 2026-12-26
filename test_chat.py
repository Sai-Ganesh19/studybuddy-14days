
from studybuddy.chat import chat

history = []

print("FinanceBuddy: Hi! I'm your personal finance learning assistant.")
print("Type 'exit' to end the conversation.\n")

while True:
    user_text = input("You: ")

    if user_text.lower() in {"exit", "quit"}:
        break

    reply, history = chat(history, user_text)

    print("\nFinanceBuddy:", reply, "\n")
