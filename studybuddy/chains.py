
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet
import time

# Get the configured language model
llm = get_llm()

# Chain 1: Explain a topic based on the learner's level
explain_prompt = ChatPromptTemplate.from_messages([
    ("system", "You explain topics to a {level} learner in under 120 words."),
    ("human", "Explain {topic}."),
])

explain_chain = explain_prompt | llm | StrOutputParser()


# Chain 2: Convert an explanation into revision points
points_prompt = ChatPromptTemplate.from_template(
    "Turn this explanation into exactly 3 short revision bullet points:\n\n{text}"
)

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)

# Generate structured flashcards
flashcard_maker = llm.with_structured_output(FlashcardSet)


def make_flashcards(topic: str):
    prompt = f"""
    Create exactly 5 beginner-friendly flashcards about {topic}.

    Each flashcard must have:
    - One short, clear question.
    - One accurate, concise answer.
    - No duplicate questions.
    """
    return flashcard_maker.invoke(prompt)


# Generate structured quiz questions
quiz_maker = llm.with_structured_output(QuizSet)


def make_quiz(topic: str):
    prompt = f"""
    Create exactly 3 beginner-friendly multiple-choice questions about {topic}.

    Each question must have:
    - Exactly 4 options.
    - One correct answer.
    - correct_index between 0 and 3.
    - correct_index must identify the correct option.
    """
    return quiz_maker.invoke(prompt)






def summarise_chain(text, progress_callback=None):
    """Summarise document text using the local Ollama model."""

    from langchain_ollama import ChatOllama

    local_llm = ChatOllama(
        model="llama3.2",
        temperature=0
    )

    prompt = ChatPromptTemplate.from_template(
        "You are a financial education assistant. "
        "Summarise the following financial learning material "
        "for a beginner in simple English using clear bullet points. "
        "Include important concepts and avoid inventing information:\n\n{text}"
    )

    chain = prompt | local_llm | StrOutputParser()

    chunk_size = 6000

    chunks = [
        text[i:i + chunk_size]
        for i in range(0, len(text), chunk_size)
    ]

    total_steps = len(chunks) + 1
    summaries = []

    # Map: Summarise each chunk
    for i, chunk in enumerate(chunks):
        print(f"Summarising chunk {i + 1}/{len(chunks)}...")

        summary = chain.invoke({"text": chunk})
        summaries.append(summary)

        if progress_callback:
            progress_callback(
                i + 1, total_steps, "Reading documents"
            )

    # Reduce: Combine all chunk summaries in one final call
    print("Combining summaries...")

    combined_text = "\n\n".join(summaries)
    final_summary = chain.invoke({"text": combined_text})

    if progress_callback:
        progress_callback(
            total_steps, total_steps, "Final summary"
        )

    return final_summary
