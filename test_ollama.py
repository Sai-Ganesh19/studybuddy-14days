
from langchain_ollama import ChatOllama

# Connect to the local Llama 3.2 model
llm = ChatOllama(
    model="llama3.2",
    temperature=0
)

# Ask a question
response = llm.invoke(
    "What is generative AI? Explain in 3 simple lines."
)

# Display the answer
print(response.content)
