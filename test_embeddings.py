import numpy as np
from langchain_huggingface import HuggingFaceEmbeddings
from studybuddy.kb import get_embeddings

# Six sentences: three finance-related and three unrelated
sentences = [
    "A budget helps people plan their income and expenses.",
    "Saving money regularly helps build an emergency fund.",
    "Inflation increases the prices of goods and services over time.",
    "A football team tries to score goals against its opponent.",
    "Plants need sunlight and water to grow.",
    "A recipe explains how to prepare a meal."
]

# Load the embedding model
emb = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Convert sentences into numerical vectors
vectors = emb.embed_documents(sentences)

# Calculate cosine similarity
def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))


# Compare every unique pair of sentences
names = ["Budget", "Saving", "Inflation", "Football", "Plants", "Recipe"]

print("\n--- COSINE SIMILARITY RESULTS ---")

for i in range(len(sentences)):
    for j in range(i + 1, len(sentences)):
        score = cosine_similarity(vectors[i], vectors[j])
        print(f"{names[i]} vs {names[j]}: {score:.3f}")



# Test our project embedding function
project_embeddings = get_embeddings()

test_vectors = project_embeddings.embed_documents([
    "Saving money helps build financial security.",
    "Football is a popular sport."
])

print("\n--- PROJECT EMBEDDING TEST ---")
print("Number of vectors:", len(test_vectors))
print("Vector dimensions:", len(test_vectors[0]))