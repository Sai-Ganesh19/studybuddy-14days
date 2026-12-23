from studybuddy.llm import get_llm

llm = get_llm()

response = llm.invoke(
    "Explain an emergency fund in two simple sentences."
)

print(response.content)