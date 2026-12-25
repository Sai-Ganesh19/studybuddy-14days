from studybuddy.chains import make_flashcards

result = make_flashcards("Prompt Templates in LangChain")

print("\n--- FLASHCARDS ---")
print("Topic:", result.topic)

for i, card in enumerate(result.cards, start=1):
    print(f"\nFlashcard {i}")
    print("Q:", card.question)
    print("A:", card.answer)