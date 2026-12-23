
from studybuddy.chains import explain_chain

response = explain_chain.invoke({
    "level": "school",
    "topic": "embeddings"
})

print("\n--- EXPLANATION ---")
print(response)



from studybuddy.chains import study_chain

# Three topics to study
topics = [
    {"level": "college", "topic": "tokens in Large Language Models (LLMs)"},
    {"level": "college", "topic": "temperature in Large Language Models (LLMs)"},
    {"level": "college", "topic": "context window in Large Language Models (LLMs)"}
]

# Run all three topics using batch()
results = study_chain.batch(topics)

for topic, result in zip(topics, results):
    print(f"\n--- {topic['topic'].upper()} ---")
    print(result)
    print("-" * 40)
