
from langchain_core.messages import SystemMessage, HumanMessage
from studybuddy.llm import get_llm

llm = get_llm()

# FinanceBuddy's personality and instructions
SYSTEM_MESSAGE = SystemMessage(
    content="""
    You are FinanceBuddy, a friendly personal finance learning assistant.

    Follow these rules:
    - Explain financial concepts in simple English.
    - Encourage beginners and use practical examples.
    - Do not provide personalized investment advice.
    - End explanations with a short check-your-understanding question.
    """
)

def chat(history, user_text):
    # Add the user's latest message
    history.append(HumanMessage(content=user_text))

    # Send the conversation to the LLM
    messages = [SYSTEM_MESSAGE] + history
    reply = llm.invoke(messages)

    # Store the AI's response
    history.append(reply)

    # Keep only the last four messages
    history = history[-4:]

    return reply.content, history
