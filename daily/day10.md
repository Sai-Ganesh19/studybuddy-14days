# Day 10 – Vector Stores and Retrievers

## What I learned

- A vector store stores document embeddings for semantic search.
- Chroma is a local vector database.
- Semantic search finds information based on meaning rather than exact keyword matching.
- Persistent storage allows us to reuse an existing index without embedding documents again.
- A retriever returns relevant document chunks for a question.
- MMR (Maximal Marginal Relevance) aims to return relevant but less repetitive results.

## Implementation

Created a persistent Chroma vector store using:

- Chroma
- Hugging Face `all-MiniLM-L6-v2` embeddings
- Chunk size: 1000
- Chunk overlap: 200
- Persistence directory: `chroma_db/`

Implemented two functions in `studybuddy/kb.py`:

- `build_index()` – creates or loads the Chroma index and adds documents only when the store is empty.
- `get_retriever()` – creates a retriever with configurable `k` and search type.

Added `chroma_db/` to `.gitignore` to keep the local vector database out of GitHub.

## Five retrieval questions

| Question | Result |
|---|---|
| What is a budget and why is it useful? | Correct passage found in finance_notes.txt |
| What is an emergency fund? | Correct passage found in finance_notes.txt |
| How does inflation affect prices? | No clearly correct passage retrieved |
| What are mutual funds? | Correct passages found in SEBI PDF, page 3 and page 6 |
| How does compound interest work? | Relevant passage found in Investor.gov webpage |

## Similarity search comparison

Question: What are mutual funds?

- k=2: Returned two highly relevant passages from the SEBI PDF.
- k=6: Returned six passages, providing broader information about mutual funds.
- MMR with k=6: Returned a more varied selection of passages from the available documents.

## Testing

Ran `python test_vector_store.py` successfully.

On the second run, Chroma detected the existing vector store and skipped indexing. This confirmed that persistent storage was working.

## Key takeaway

I learned how to store document embeddings in Chroma, retrieve relevant information using semantic search, and compare similarity search with MMR.

FinanceBuddy can now retrieve relevant chunks from its knowledge base instead of relying only on the language model's general knowledge.