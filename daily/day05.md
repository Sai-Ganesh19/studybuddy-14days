# Day 5 – Structured Output: Flashcards and Quizzes

## What I learned

- **Structured Output:** Why applications need data with fixed fields instead of plain-text responses.
- **Pydantic Models:** Define the expected structure and data types using Python classes.
- **Field Validation:** Use constraints to check generated data.
- **`with_structured_output()`:** Makes the LLM return data matching a Pydantic model.

## What I built

Created `studybuddy/schemas.py` with four Pydantic models:

- `Flashcard` – stores a question and answer.
- `FlashcardSet` – stores exactly five flashcards.
- `QuizQuestion` – stores a question, four options and the correct answer index.
- `QuizSet` – stores exactly three quiz questions.

Updated `studybuddy/chains.py` with:

- `make_flashcards(topic)` – generates five beginner-friendly flashcards.
- `make_quiz(topic)` – generates three multiple-choice questions.

## Testing

- Generated five flashcards about Prompt Templates in LangChain.
- Generated three multiple-choice quiz questions.
- Validated four options per question and the correct answer index (0–3).
- Ran an interactive terminal quiz and calculated the score.

**Quiz result: 2/3**

## Key takeaway

Structured output makes LLM responses easier for Python applications to process, validate and use.