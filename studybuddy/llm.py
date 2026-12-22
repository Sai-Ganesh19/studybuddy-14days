
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq


def get_llm():
    """Create and return the Groq chat model."""

    load_dotenv()

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY is missing. Check your .env file.")

    llm = ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0.3,
        api_key=api_key
    )

    return llm
