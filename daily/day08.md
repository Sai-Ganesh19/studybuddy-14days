
# Day 8 – Load Documents and Summarise Them

## What I Learned

Today I learned how AI applications can read and summarise external documents using LangChain.

### 1. LangChain Documents
A Document contains:
- `page_content`: The actual text extracted from a document.
- `metadata`: Additional information such as filename, page number and source.

### 2. Document Loaders
I explored different loaders:
- `PyPDFLoader` – loads PDF files.
- `TextLoader` – loads text files.
- `WebBaseLoader` – extracts content from webpages.

### 3. Summarisation Strategies

**Stuff Method**
- Combines all document text into one prompt.
- Sends the entire content to the LLM in one request.
- Suitable for smaller documents.
- Faster, but limited by the model's context window.

**Map-Reduce Method**
- Divides large documents into smaller chunks.
- Summarises each chunk separately (Map).
- Combines the individual summaries into a final summary (Reduce).
- Suitable for larger documents.

## My Experiment

I tested both approaches using different sources.

| Method | Source | Time |
|---|---|---:|
| Stuff | Investor.gov webpage | 1.23 seconds |
| Map-Reduce | SEBI mutual funds PDF (25 pages) | 197.54 seconds |

**Observation:** Stuff was faster in my experiment. Map-Reduce took longer because it required multiple LLM calls. Since I used different documents, this was not a direct performance comparison.

## Project: FinanceBuddy

I extended FinanceBuddy with a new feature called **Summarise My Notes**.

### Features implemented
- Automatically discovers PDF and text files in the `data/` folder.
- Loads PDF content using PyPDFLoader.
- Loads text notes using TextLoader.
- Fetches webpage content using WebBaseLoader.
- Uses Map-Reduce to summarise larger amounts of content.
- Displays document processing progress in Streamlit.
- Generates beginner-friendly financial summaries.

### Documents used
- SEBI Introduction to Mutual Funds PDF.
- Personal Finance Basics text file.
- Investor.gov Introduction to Investing webpage.

**Final test:** FinanceBuddy successfully loaded and summarised 27 documents/pages, including 25 PDF pages, one text document and one webpage.

### Model choice

I initially used Groq GPT-OSS 120B, but reached its daily request limit while processing the larger document collection.

I switched document summarisation to local Ollama Llama 3.2. This allowed FinanceBuddy to process the documents without depending on Groq's daily request quota. Other application features continue using Groq.

## Key Takeaways

- Learned how to load information from PDFs, text files and webpages.
- Understood the difference between Stuff and Map-Reduce.
- Learned why large documents need to be split into smaller chunks.
- Understood how API rate limits affect real-world AI applications.
- Built an automatic document summarisation feature in FinanceBuddy.

**Day 8 completed!**
