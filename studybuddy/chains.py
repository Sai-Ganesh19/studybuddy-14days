
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from studybuddy.llm import get_llm
from studybuddy.schemas import FlashcardSet, QuizSet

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