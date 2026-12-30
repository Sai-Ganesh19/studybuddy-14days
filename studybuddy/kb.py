from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma


def split_docs(docs):
    """Split documents into smaller chunks."""

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(docs)

    return chunks


def get_embeddings():
    """Load the Hugging Face embedding model."""

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    return embeddings


def build_index(docs, persist_directory="chroma_db"):
    """Create or load a persistent Chroma vector store."""

    store = Chroma(
        collection_name="studybuddy",
        embedding_function=get_embeddings(),
        persist_directory=persist_directory
    )

    # Add documents only when the vector store is empty
    if not store.get(limit=1)["ids"]:
        chunks = split_docs(docs)
        store.add_documents(chunks)
        print("Documents successfully added to Chroma!")

    else:
        print("Existing vector store found. Skipping indexing.")

    return store


def get_retriever(store, k=4, search_type="similarity"):
    """Create a retriever for searching relevant document chunks."""

    retriever = store.as_retriever(
        search_type=search_type,
        search_kwargs={"k": k}
    )

    return retriever