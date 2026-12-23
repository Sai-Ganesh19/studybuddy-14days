# Day 4 – Prompt Templates and First Chains

## What I learned

- **Prompt Templates:** Create reusable prompts with dynamic inputs such as `{topic}` and `{level}`.
- **LCEL (LangChain Expression Language):** Connect components using the pipe (`|`) operator.
- **StrOutputParser:** Converts the AI model's response into plain text.
- **`.batch()`:** Runs a chain on multiple inputs.
- **Workflows vs Agents:** A workflow follows fixed steps defined by the developer, while an agent lets the model decide which steps or tools to use.

## What I built

Created two LangChain chains in `studybuddy/chains.py`:

1. **explain_chain:** Explains a topic based on the learner's level.
2. **study_chain:** Takes the explanation and converts it into exactly three revision points.

## Topics tested

Used `.batch()` to generate revision points for:

- Tokens in Large Language Models
- Temperature in Large Language Models
- Context Window in Large Language Models

## Key takeaway

Built my first two-step AI workflow using LangChain prompt templates, LCEL, and output parsers.