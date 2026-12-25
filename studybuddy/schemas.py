
from pydantic import BaseModel, Field


# One flashcard
class Flashcard(BaseModel):
    question: str = Field(description="A short question")
    answer: str = Field(description="A clear, one-line answer")


# Collection of exactly five flashcards
class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard] = Field(min_length=5, max_length=5)


# One multiple-choice quiz question
class QuizQuestion(BaseModel):
    question: str = Field(description="A clear quiz question")

    options: list[str] = Field(
        description="Exactly four answer options",
        min_length=4,
        max_length=4
    )

    correct_index: int = Field(
        description="Zero-based index of the correct option (0 to 3)",
        ge=0,
        le=3
    )


# Collection of exactly three quiz questions
class QuizSet(BaseModel):
    topic: str
    questions: list[QuizQuestion] = Field(
        min_length=3,
        max_length=3
    )

