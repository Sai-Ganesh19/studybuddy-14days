
# Day 6 – A Chatbot That Remembers

## What I learned

- **Stateless LLMs:** Each LLM call starts without automatically remembering previous calls.
- **Chat History:** Sending previous messages with each request gives the LLM conversation context.
- **History Trimming:** Keeping only recent messages reduces token usage but can cause the chatbot to forget older information.
- **System Message:** Defines the chatbot's personality, behaviour and rules.

## What I built

Created `studybuddy/chat.py` with:

- A `chat(history, user_text)` function.
- FinanceBuddy's system persona.
- Conversation history management.
- A trimming rule that keeps the last four messages.

Created `test_chat.py` to test the chatbot through a terminal conversation.

## Testing and observations

- Without trimming, FinanceBuddy remembered my name and learning goal.
- With trimming, FinanceBuddy forgot older information after those messages were removed.
- The chatbot followed its persona by explaining concepts in simple language, giving examples and asking check-your-understanding questions.

## Key takeaway

LLMs do not automatically remember previous conversations. Chat history provides context, while trimming helps control token usage at the cost of older context.
