

# Day 9 – Text Splitting and Embeddings

## 1. What I learned

- **Text splitting:** Large documents are divided into smaller chunks so they are easier to search and process.
- **Chunk size:** Controls the maximum size of each chunk.
- **Chunk overlap:** Repeats some text between consecutive chunks to preserve context.
- **Embeddings:** Convert text into numerical vectors that represent its meaning.
- **Cosine similarity:** Measures how similar two vectors are. Higher scores generally indicate greater similarity.

## 2. Chunking experiment

I loaded my FinanceBuddy documents using `load_all("data")`.

- Original documents loaded: **27**
- Splitter used: `RecursiveCharacterTextSplitter`
- Chunk overlap: 200 characters

### Results

| Chunk size | Total chunks |
|---:|---:|
| 300 | 208 |
| 1000 | 44 |
| 2000 | 35 |

### Observations

- A smaller chunk size creates more chunks.
- A larger chunk size creates fewer chunks.
- With a 300-character chunk size, I observed repeated text between consecutive chunks because of the 200-character overlap.
- With 1000 and 2000 characters, the boundary check displayed a boundary between the presentation title and disclaimer in the PDF.

### My choice

I selected **1000 characters with 200 characters overlap** for FinanceBuddy.

This provides a balance between keeping enough context in each chunk and creating manageable chunks for searching.

## 3. Embedding experiment

I used the Hugging Face model:

`sentence-transformers/all-MiniLM-L6-v2`

I tested six sentences:
- Three finance-related sentences.
- Three unrelated sentences about football, plants and recipes.

I generated embeddings and calculated cosine similarity for all 15 unique pairs.

### Cosine similarity results

| Sentence pair | Similarity |
|---|---:|
| Budget vs Saving | 0.516 |
| Budget vs Inflation | 0.274 |
| Budget vs Football | 0.138 |
| Budget vs Plants | 0.118 |
| Budget vs Recipe | 0.167 |
| Saving vs Inflation | 0.189 |
| Saving vs Football | 0.085 |
| Saving vs Plants | 0.137 |
| Saving vs Recipe | 0.056 |
| Inflation vs Football | -0.001 |
| Inflation vs Plants | 0.035 |
| Inflation vs Recipe | 0.015 |
| Football vs Plants | 0.007 |
| Football vs Recipe | 0.184 |
| Plants vs Recipe | 0.076 |

### Observations

- Budget and saving had the highest similarity score: **0.516**.
- Budget and inflation had a moderate similarity score: **0.274**.
- Most unrelated pairs had relatively low similarity scores.
- One surprising result was football and recipe, with a score of **0.184**, higher than some other unrelated pairs.

This showed me that similarity scores are not perfect topic classifiers. They measure how close the sentence representations are, not whether two sentences belong to exactly the same topic.

## 4. FinanceBuddy implementation

Created `studybuddy/kb.py` with two functions:

- `split_docs(docs)` – splits documents using 1000-character chunks and 200-character overlap.
- `get_embeddings()` – loads the `all-MiniLM-L6-v2` embedding model.

### Testing

**Chunking test**
- Successfully loaded 27 original documents.
- `split_docs()` generated 44 chunks.

**Embedding test**
- Successfully generated embeddings using `get_embeddings()`.
- Tested two sentences.
- Generated 2 vectors.
- Each vector contained **384 dimensions**.

## 5. Files and dependencies

Created:
- `studybuddy/kb.py`
- `test_chunking.py`
- `test_embeddings.py`

Added dependencies to `requirements.txt`:
- `langchain-text-splitters`
- `langchain-huggingface`
- `numpy`
- `sentence-transformers`

## 6. Key takeaway

Today I learned how to split documents into smaller chunks and convert sentences into numerical embeddings.

This is an important step towards building a knowledge base for FinanceBuddy, where relevant information can be retrieved based on meaning rather than only exact keyword matches.

