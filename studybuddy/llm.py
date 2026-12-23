
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama


def get_llm():
    """Create and return the selected language model."""

    load_dotenv()

    provider = os.getenv("LLM_PROVIDER", "groq").lower()

    if provider == "groq":
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError("GROQ_API_KEY is missing. Check your .env file.")

        return ChatGroq(
            model="openai/gpt-oss-120b",
            temperature=0.3,
            api_key=api_key
        )

    elif provider == "ollama":
        return ChatOllama(
            model="llama3.2",
            temperature=0.3
        )

    else:
        raise ValueError(
            f"Unsupported LLM_PROVIDER: {provider}. Use 'groq' or 'ollama'."
        )