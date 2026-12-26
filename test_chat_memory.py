
from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

llm = get_llm()

history = [
    SystemMessage(
        content="You are FinanceBuddy, a friendly learning assistant."
    )
]

while True:
    user_text = input("You: ")

    if user_text.lower() in {"quit", "exit"}:
        break

    history.append(HumanMessage(content=user_text))

    reply = llm.invoke(history)

    history.append(reply)

    history = [history[0]] + history[-4:]

    print("FinanceBuddy:", reply.content)
