
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from studybuddy.llm import get_llm
from studybuddy.kb import get_retriever


rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are FinanceBuddy, a study assistant. "
        "Answer only using the provided context. "
        "Do not use outside knowledge. "
        "If the context does not contain the answer, "
        "say exactly: I don't know from these notes. "
        "After your answer, include a Sources section. "
        "Use the exact source filename and page number from the context. "
        "If a document has no page number, write Page: N/A. "
        "Never invent source names or page numbers.\n\n"
        "Context:\n{context}"
    ),
    ("human", "{question}")
])


def format_docs(docs):
    """Format retrieved documents with their source information."""

    return "\n\n".join(
        f"[Source: {d.metadata.get('source', 'Unknown')} | "
        f"Page: {d.metadata.get('page', 'N/A')}]\n"
        f"{d.page_content}"
        for d in docs
    )


def create_rag_chain(store):
    """Create a RAG chain using the existing Chroma vector store."""

    retriever = get_retriever(store, k=4)

    rag_chain = (
        {
            "context": retriever | format_docs,
            "question": RunnablePassthrough()
        }
        | rag_prompt
        | get_llm()
        | StrOutputParser()
    )

    return rag_chain, retriever
