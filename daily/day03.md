
# Day 3 – Open and Closed Models: Groq and Ollama

**Date:** 23 December 2026
**Project:** FinanceBuddy

## 1. What I learned

- Open-weight models can be downloaded and run locally.
- Closed models are generally accessed through cloud APIs.
- Ollama allows us to run AI models on our own computers.
- Groq provides cloud-based access to language models.
- LangChain provides a common interface to interact with different model providers.
- Model selection involves balancing speed, quality, cost and privacy.

## 2. Models compared

| Model | Provider | Type |
|---|---|---|
| GPT-OSS 120B | Groq | Cloud |
| GPT-OSS 20B | Groq | Cloud |
| Llama 3.2 (3B) | Ollama | Local |

## 3. Response time comparison

Used the same three prompts for all models.

| Prompt | GPT-OSS 120B | GPT-OSS 20B | Llama 3.2 |
|---|---:|---:|---:|
| Generative AI | 0.70 sec | 0.58 sec | 5.02 sec |
| Compound interest | 1.47 sec | 1.25 sec | 24.15 sec |
| Emergency fund | 2.43 sec | 1.53 sec | 22.90 sec |
| Average | 1.53 sec | 1.12 sec | 17.36 sec |

## 4. Answer quality evaluation

My initial subjective evaluation (out of 5):

| Model | Quality Score |
|---|---:|
| GPT-OSS 120B | 5/5 |
| GPT-OSS 20B | 5/5 |
| Llama 3.2 | 4/5 |

## 5. Observations

- GPT-OSS 20B was the fastest in my experiment.
- GPT-OSS 120B provided detailed and structured answers.
- Llama 3.2 successfully ran locally through Ollama.
- Llama 3.2 was slower than the Groq models in my experiment.
- Cloud-based inference was faster in this test.
- Llama 3.2 did not consistently follow the requested three-line format.

## 6. Tools and packages

- Ollama
- LangChain
- langchain-groq
- langchain-ollama
- Python
- Groq API

## 7. Key takeaway

Different models offer different trade-offs between speed, response quality and local execution.

GPT-OSS 20B looks promising for FinanceBuddy based on my initial tests because of its response speed and clear explanations.

## 8. Provider switching with LangChain

Updated `studybuddy/llm.py` to support two providers using the `LLM_PROVIDER` environment variable.

- `LLM_PROVIDER=groq` connects to Groq using GPT-OSS 120B.
- `LLM_PROVIDER=ollama` runs Llama 3.2 locally through Ollama.

Tested both providers successfully using the same Python test file.

This allows FinanceBuddy to switch between cloud-based and local models without changing the application code.

## 9. Final takeaway

GPT-OSS 20B was the fastest model in my initial comparison, while GPT-OSS 120B also provided detailed answers.

Ollama successfully ran Llama 3.2 locally, although it was slower on my laptop.

For now, Groq is my preferred provider for FinanceBuddy, with Ollama available as a local alternative.
