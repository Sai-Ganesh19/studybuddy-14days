# Day 2 – Set Up and Make Your First LLM Call

**Date:** 22 December 2026  
**Project:** FinanceBuddy  
**LLM Provider:** Groq  
**Model:** openai/gpt-oss-120b

## 1. What I completed

- Created a Python virtual environment using `python -m venv .venv`.
- Activated the virtual environment.
- Installed LangChain, LangChain-Groq and python-dotenv.
- Created a Groq API key and stored it in `.env`.
- Configured `.gitignore` to protect environment variables.
- Created a reusable LLM connection in `studybuddy/llm.py`.
- Successfully made my first LLM API call.

## 2. System Message Experiment

I asked the same question using three different system messages.

**Question:** Explain what an LLM is in 3 short lines.

| System message | Observation |
|---|---|
| Patient teacher | Simple, beginner-friendly explanation |
| Strict examiner | Formal and technical explanation |
| Cricket friend | Used cricket analogies |

**Learning:** System messages guide the model's behaviour, tone and style of response.

## 3. Temperature Experiment

I asked the model to explain compound interest using a real-life example.

| Temperature | Observation |
|---|---|
| 0 | More predictable and structured response |
| 1 | More varied and creative response |

**Learning:** Temperature influences the variation in generated responses. Higher temperature can produce more diverse outputs.

## 4. Key Concepts Learned

- LLM and its basic purpose.
- LangChain as an interface for working with language models.
- API keys and environment variables.
- System messages and human messages.
- Temperature and model configuration.
- Reusable Python functions for LLM connections.

## 5. Project Files

- `studybuddy/llm.py`
- `.env`
- `.env.example`
- `.gitignore`
- `requirements.txt`
- `test_llm.py`

## 6. Outcome

Successfully connected FinanceBuddy to Groq using LangChain and experimented with system messages and temperature settings.

**Day 2 completed – My first LLM integration is working!**