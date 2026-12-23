
import time
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama
from dotenv import load_dotenv
import os

# Load API key from .env
load_dotenv()

# Configure three models
models = {
    "Groq GPT-OSS 120B": ChatGroq(
        model="openai/gpt-oss-120b",
        temperature=0,
        api_key=os.getenv("GROQ_API_KEY")
    ),

    "Groq GPT-OSS 20B": ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=0,
        api_key=os.getenv("GROQ_API_KEY")
    ),

    "Local Llama 3.2": ChatOllama(
        model="llama3.2",
        temperature=0
    )
}

# Same three questions for every model
prompts = [
    "What is generative AI? Explain in 3 simple lines.",
    "Explain compound interest using a simple real-life example.",
    "What is an emergency fund and why is it important?"
]

# Compare models
for model_name, model in models.items():

    print("\n" + "=" * 60)
    print(f"MODEL: {model_name}")
    print("=" * 60)

    for prompt in prompts:
        start_time = time.time()

        try:
            response = model.invoke(prompt)
            elapsed_time = time.time() - start_time

            print(f"\nQuestion: {prompt}")
            print(f"Time taken: {elapsed_time:.2f} seconds")
            print(f"Answer: {response.content}")

        except Exception as error:
            print(f"\nQuestion: {prompt}")
            print(f"Error: {error}")
