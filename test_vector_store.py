from pathlib import Path

from studybuddy.kb import build_index, get_retriever


# Load the existing persistent vector store
store = build_index(docs=[])

# Create a retriever
retriever = get_retriever(store, k=3)





# Five questions about personal finance
questions = [
    "What is a budget and why is it useful?",
    "What is an emergency fund?",
    "How does inflation affect prices?",
    "What are mutual funds?",
    "How does compound interest work?"
]


# Search for relevant chunks
for question in questions:

    print("\n" + "=" * 60)
    print("QUESTION:", question)
    print("=" * 60)

    results = retriever.invoke(question)

    for doc in results:

        source = Path(doc.metadata.get("source", "Unknown")).name
        page = doc.metadata.get("page", "N/A")

        snippet = doc.page_content[:200]
        snippet = snippet.encode("ascii", "ignore").decode()

        print("\nSource:", source)
        print("Page:", page)
        print("Content:", snippet)


# Compare similarity search and MMR
question = "What are mutual funds?"

print("\n\n========== k=2 ==========")
for doc in store.similarity_search(question, k=2):
    print("\nSource:", Path(doc.metadata.get("source", "Unknown")).name)
    print("Page:", doc.metadata.get("page", "N/A"))
    print("Content:", doc.page_content[:200])

print("\n\n========== k=6 ==========")
for doc in store.similarity_search(question, k=6):
    print("\nSource:", Path(doc.metadata.get("source", "Unknown")).name)
    print("Page:", doc.metadata.get("page", "N/A"))
    print("Content:", doc.page_content[:200])

print("\n\n========== MMR (k=6) ==========")
for doc in store.max_marginal_relevance_search(
    question, k=6, fetch_k=20
):
    print("\nSource:", Path(doc.metadata.get("source", "Unknown")).name)
    print("Page:", doc.metadata.get("page", "N/A"))
    print("Content:", doc.page_content[:200])