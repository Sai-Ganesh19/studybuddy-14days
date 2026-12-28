
from studybuddy.loaders import load_all
from studybuddy.chains import summarise_chain

# Load all documents
documents = load_all("data")

# Combine document text for testing
text = "\n\n".join(
    doc.page_content for doc in documents[:3]
)

print("--- DOCUMENT SUMMARY ---")
summary = summarise_chain(text)
print(summary)
