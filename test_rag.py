
from studybuddy.kb import build_index
from studybuddy.rag import create_rag_chain


# Load the existing Chroma vector store
store = build_index(docs=[])

# Create the RAG chain
rag_chain, retriever = create_rag_chain(store)


# Five questions covered by our notes
answerable_questions = [
    "What is a budget and why is it useful?",
    "What is an emergency fund?",
    "How does inflation affect prices?",
    "What are mutual funds?",
    "How does compound interest work?"
]


# Two questions not covered by our notes
unanswerable_questions = [
    "What is a transformer in electrical engineering?",
    "How does photosynthesis work?"
]


# Test answerable questions
print("\n" + "=" * 60)
print("ANSWERABLE QUESTIONS")
print("=" * 60)

for question in answerable_questions:
    print(f"\nQUESTION: {question}")

    answer = rag_chain.invoke(question)
    print("ANSWER:", answer)

    print("\nRETRIEVED SOURCES:")
    for doc in retriever.invoke(question):
        print(
            f"- {doc.metadata.get('source', 'Unknown')} "
            f"| Page: {doc.metadata.get('page', 'N/A')}"
        )


# Test unanswerable questions
print("\n" + "=" * 60)
print("UNANSWERABLE QUESTIONS")
print("=" * 60)

for question in unanswerable_questions:
    print(f"\nQUESTION: {question}")

    answer = rag_chain.invoke(question)
    print("ANSWER:", answer)
