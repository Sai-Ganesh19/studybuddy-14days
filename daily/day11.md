
# Day 11 – Build a RAG Chatbot With Sources

## Objective
Built a Retrieval-Augmented Generation (RAG) chatbot that answers questions using FinanceBuddy's knowledge base and displays supporting sources.

## Concepts Learned
- Closed-book vs open-book LLMs
- Retrieval-Augmented Generation (RAG)
- Retrieve, Augment and Generate
- Grounding answers in retrieved context
- Source attribution
- Handling questions outside the knowledge base

## Implementation

### New file
- `studybuddy/rag.py`

### Main components
- `create_rag_chain(store)` – creates the RAG pipeline.
- `get_retriever(store, k=4)` – retrieves relevant document chunks.
- `format_docs(docs)` – formats chunks with source and page metadata.
- `rag_prompt` – instructs the LLM to answer only from the retrieved context.
- `get_llm()` – uses the existing Groq/Ollama model configuration.

### Application changes
- Added an Ask my notes mode to Streamlit.
- Added question input and answer display.
- Added a source expander showing filenames, page numbers and retrieved content.
- Displays a message when the notes do not contain the answer.

## Testing

### Answerable questions
Tested five questions:
1. What is a budget and why is it useful?
2. What is an emergency fund?
3. How does inflation affect prices?
4. What are mutual funds?
5. How does compound interest work?

All five received relevant answers.

### Unanswerable questions
1. What is a transformer in electrical engineering?
2. How does photosynthesis work?

Both correctly returned:

"I don't know from these notes."

## Result
Successfully integrated RAG into FinanceBuddy with source retrieval and grounding.

**Project milestone: StudyBuddy v0.2**
