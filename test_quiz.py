
from studybuddy.chains import make_quiz

result = make_quiz("Prompt Templates in LangChain")

print("\n--- STUDYBUDDY QUIZ ---")
print("Topic:", result.topic)

score = 0

for i, question in enumerate(result.questions, start=1):
    print(f"\nQuestion {i}: {question.question}")

    for index, option in enumerate(question.options):
        print(f"{index + 1}. {option}")

    # Validate quiz data
    if len(question.options) != 4:
        print("Invalid question: Expected exactly 4 options.")
        continue

    if not 0 <= question.correct_index <= 3:
        print("Invalid question: Correct index must be between 0 and 3.")
        continue

    answer = input("Your answer (1-4): ")

    if answer.isdigit() and int(answer) - 1 == question.correct_index:
        print("Correct!")
        score += 1
    else:
        print("Incorrect!")
        print("Correct answer:", question.options[question.correct_index])

print(f"\nYour final score: {score}/{len(result.questions)}")
