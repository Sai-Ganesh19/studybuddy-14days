# Day 12 – Introduction to n8n

## Objective
Learn the basics of n8n and build a simple AI-powered workflow using HTTP Request, Edit Fields, and Groq.

## What I learned

### 1. Triggers vs Actions
- Triggers start a workflow.
- Action nodes perform tasks after a workflow starts.
- Manual Trigger starts the workflow when Execute Workflow is clicked.

### 2. JSON Items
- n8n passes data between nodes as JSON items.
- Each item contains fields that the next node can access.
- Example: `title` and `extract` from Wikipedia.

### 3. Expressions
Expressions help access and transform incoming data.

Examples:
- `{{ $json.title }}` – gets the article title.
- `{{ $json.extract.slice(0, 800) }}` – gets the first 800 characters of the article.

### 4. Nodes Used
- Manual Trigger – starts the workflow.
- HTTP Request – fetches a Wikipedia article about Transformer architecture.
- Edit Fields – keeps only the title and article extract.
- Basic LLM Chain – sends the content to an AI model.
- Groq Chat Model – generates the response using `openai/gpt-oss-120b`.

## Workflow

Manual Trigger → HTTP Request → Edit Fields → Basic LLM Chain

Groq Chat Model is connected to the Chat Model input of Basic LLM Chain.

## Output

Successfully generated exactly 3 beginner-friendly bullet points explaining Transformer architecture.

## Key Takeaway

Today I learned how to connect APIs, transform JSON data, use expressions, and integrate an LLM into a visual workflow using n8n.
## Workflow Screenshot

The screenshot below shows the complete n8n workflow with successful executions.

![Day 12 n8n Workflow](../n8n/day12-workflow.png)
