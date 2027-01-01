# Day 13 – Building Your First AI Agent in n8n

## What I learned

Today I built my first AI Agent using n8n.

- **Chat Trigger:** Starts the workflow when a user sends a message.
- **AI Agent:** Understands the user's request and decides which tool to use.
- **Groq Chat Model:** Provides the language model for the agent.
- **Simple Memory:** Remembers recent conversation context. I used a context window length of 5.
- **Wikipedia Tool:** Retrieves factual information.
- **Calculator Tool:** Performs mathematical calculations.
- **System Message:** Defines the agent's role and behaviour.

## Workflow

Chat Trigger → AI Agent

Connected to the AI Agent:
- Groq Chat Model
- Simple Memory
- Wikipedia Tool
- Calculator Tool

## Execution screenshots

### Wikipedia Tool Execution

The AI Agent selected the Wikipedia tool to answer a factual question.

![Wikipedia Tool Execution](../n8n/day13-wikipedia-execution.png)

### Calculator Tool Execution

The AI Agent selected the Calculator tool to perform the calculation.

![Calculator Tool Execution](../n8n/day13-calculator-execution.png)

## Tests performed

1. **Learning topic:** Told StudyBuddy I was learning Artificial Intelligence and Machine Learning. It provided a beginner-friendly explanation.
2. **Wikipedia test:** Asked who invented the World Wide Web and when. It correctly identified Tim Berners-Lee and 1989. Wikipedia tool was executed.
3. **Calculator test:** Asked it to calculate 250 rows × 8 columns. It returned 2,000. Calculator tool was executed.
4. **Memory test:** Asked what subject I had mentioned earlier in the same conversation. It correctly remembered Artificial Intelligence and Machine Learning.

All four tests were successful.

## Basic LLM Chain vs AI Agent

- **Basic LLM Chain:** Follows a predefined sequence of steps.
- **AI Agent:** Decides which tools to use based on the user's question.

## What I learned today

I learned how to build an AI Agent, connect tools, configure memory, write a system message, and inspect tool executions in n8n.

**Project:** StudyBuddy v0.3 – AI Agent