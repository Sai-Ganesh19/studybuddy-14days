
import time

from langchain_community.document_loaders import PyPDFLoader, WebBaseLoader
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

# Create summarisation chain
prompt = ChatPromptTemplate.from_template(
    "Summarise the following content for a beginner in 5 bullet points:\n\n{text}"
)

summarise = prompt | get_llm() | StrOutputParser()

# Read webpage URL from data folder
with open("data/web_sources.txt", "r", encoding="utf-8") as file:
    website_url = file.read().strip()

# Load webpage
web_docs = WebBaseLoader(website_url).load()

# Load PDF
pdf_docs = PyPDFLoader(
    "data/sebi_introduction_to_mutual_funds.pdf"
).load()

# 1. STUFF: Summarise webpage
print("\n--- STUFF SUMMARISATION: WEBPAGE ---")

web_text = web_docs[0].page_content[:8000]

start = time.time()
web_summary = summarise.invoke({"text": web_text})
stuff_time = time.time() - start

print(web_summary)
print(f"\nStuff time: {stuff_time:.2f} seconds")

# 2. MAP-REDUCE: Summarise PDF
print("\n--- MAP-REDUCE SUMMARISATION: PDF ---")

start = time.time()

# Map: Summarise each PDF page one at a time
page_summaries = []

for i, page in enumerate(pdf_docs):
    print(f"Summarising page {i + 1}/{len(pdf_docs)}...")

    summary = summarise.invoke({"text": page.page_content})
    page_summaries.append(summary)

    time.sleep(7)

# Reduce: Summarise all page summaries
pdf_summary = summarise.invoke(
    {"text": "\n\n".join(page_summaries)}
)

map_reduce_time = time.time() - start

print(pdf_summary)
print(f"\nMap-Reduce time: {map_reduce_time:.2f} seconds")
