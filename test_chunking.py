
from langchain_text_splitters import RecursiveCharacterTextSplitter
from studybuddy.loaders import load_all
from studybuddy.kb import split_docs

# Load all our documents
documents = load_all("data")

print("Total original documents:", len(documents))

# Test three chunk sizes
for size in [300, 1000, 2000]:

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=size,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(documents)

    print(f"\nChunk size: {size}")
    print("Total chunks:", len(chunks))

    print("First chunk:")
    print(chunks[0].page_content[:300])

    print("\nChecking chunk boundaries:")

    for i in range(len(chunks) - 1):
        if chunks[i].metadata.get("source") == chunks[i + 1].metadata.get("source"):
            print("\nEnd of chunk:")
            print(chunks[i].page_content[-120:])

            print("Start of next chunk:")
            print(chunks[i + 1].page_content[:120])

            break



    # Test our project chunking function
chunks = split_docs(documents)

print("\n--- PROJECT CHUNKING TEST ---")
print("Total chunks:", len(chunks))
print("First chunk:", chunks[0].page_content[:200])
