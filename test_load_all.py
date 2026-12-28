
from studybuddy.loaders import load_all

documents = load_all("data")

print("Total documents loaded:", len(documents))

print("\nDocuments by source:")

sources = {}

for doc in documents:
    source = doc.metadata.get("source", "Unknown")
    sources[source] = sources.get(source, 0) + 1

for source, count in sources.items():
    print(f"{source}: {count} documents")

print("\nFirst document metadata:")
print(documents[0].metadata)
