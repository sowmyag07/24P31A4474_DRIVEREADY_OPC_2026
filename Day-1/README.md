# Day 1 – AI Bakery Chatbot

## Objective
Build a simple AI chatbot for Sweet Crumbs Home Bakery using LangChain and Groq.

## Tasks
1. Install and import the required LangChain Groq library.
2. Connect to the Groq API using the API key.
3. Initialize the ChatGroq model.
4. Create a system prompt with the bakery's rules.
5. Create an `ask()` function to send questions to the chatbot.
6. Test the chatbot with a customer question.
7. Demonstrate Prompt Guard to check an unsafe prompt.

## Bakery Rules
- Cakes are baked to order.
- Customers must give 24 hours' notice.
- Eggless cake options are available.
- Do not promise delivery times.
- If information is unknown, say so.
- Reply politely in fewer than 60 words.

## Libraries Used
- LangChain Groq
- Groq API
- Prompt Guard

## Sample Test
**Question:** Can I get my order tomorrow?

**Expected behavior:** The chatbot should politely explain the 24-hour notice requirement without promising a delivery time.

## Learning Outcome
Learn how to connect an LLM, use a system prompt, create a chatbot function, and demonstrate prompt safety checking.
