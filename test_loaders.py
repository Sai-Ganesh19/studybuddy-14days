
from langchain_community.document_loaders import PyPDFLoader, TextLoader, WebBaseLoader

# 1. Load PDF
pdf_docs = PyPDFLoader("data/sebi_introduction_to_mutual_funds.pdf").load()

# 2. Load text file
text_docs = TextLoader("data/finance_notes.txt", encoding="utf-8").load()

# 3. Load webpage
web_docs = WebBaseLoader(
    "https://www.investor.gov/introduction-investing"
).load()

# Print document counts and metadata
print("\n--- PDF ---")
print("Documents:", len(pdf_docs))
print("Metadata:", pdf_docs[0].metadata)

print("\n--- TEXT FILE ---")
print("Documents:", len(text_docs))
print("Metadata:", text_docs[0].metadata)

print("\n--- WEBPAGE ---")
print("Documents:", len(web_docs))
print("Metadata:", web_docs[0].metadata)
