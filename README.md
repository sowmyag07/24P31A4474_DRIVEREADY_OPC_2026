# Day 5 – RAG FAQ and Agent Memory

## Objective
To develop an intelligent AI agent for Sweet Crumbs Home Bakery using Retrieval-Augmented Generation (RAG) and conversation memory.

## Task Description
In this task, an AI-powered bakery assistant is developed to answer customer questions, retrieve bakery policies, remember conversations, and manage cake orders.

The agent uses ChromaDB to store and retrieve frequently asked questions and LangGraph memory to maintain conversation history.

## Technologies Used
- Python
- LangChain
- LangChain-Groq
- LangGraph
- ChromaDB
- Google Sheets
- Pydantic
- Google Colab

## Concepts Learned

### 1. Retrieval-Augmented Generation (RAG)
RAG is a technique in which the AI retrieves relevant information from a knowledge base before generating an answer.

In this task, bakery FAQs and policies are stored in ChromaDB. When a customer asks a question, the system searches for relevant information and provides it to the AI agent.

### 2. ChromaDB
ChromaDB is a vector database used to store and retrieve information based on semantic similarity.

It helps the chatbot find relevant bakery information such as:
- Delivery details
- Payment methods
- Cancellation policies
- Cake storage instructions
- Allergen information

### 3. Agent Memory
Agent memory allows the chatbot to remember previous messages in a conversation.

LangGraph's `InMemorySaver` is used as a checkpointer to store conversation state during execution.

### 4. Thread ID
A thread ID identifies a particular conversation.

Using the same thread ID allows the agent to continue a conversation with its previous context.

### 5. AI Agent with Tools
The agent uses tools to perform specific tasks:
- `get_price()` – retrieves cake prices.
- `is_open()` – checks bakery opening hours.
- `log_order()` – validates and saves customer orders.
- `search_faq()` – retrieves relevant bakery policies.

## Implementation
The system is implemented in the following steps:

1. Configure the Groq API key and language model.
2. Connect Google Sheets for order management.
3. Define the bakery menu and opening hours.
4. Create a Pydantic model to validate orders.
5. Define tools for price checking, opening hours, and order logging.
6. Store bakery FAQs in ChromaDB.
7. Create a FAQ search tool for retrieving relevant information.
8. Create the AI agent using LangChain.
9. Add conversation memory using LangGraph.
10. Test the chatbot with customer questions and follow-up messages.

## Expected Output
The chatbot should be able to:

- Answer bakery policy questions using retrieved FAQ information.
- Provide accurate prices and opening hours using tools.
- Remember customer details within the same conversation.
- Validate customer order information.
- Save confirmed orders in Google Sheets.

## Learning Outcome
This task helped in understanding how RAG improves AI responses by providing relevant information from a knowledge base.

It also demonstrated how agent memory maintains conversation context and how tools allow an AI agent to perform practical tasks.

## Conclusion
The Day 5 task successfully combines RAG, ChromaDB, LangChain tools, and LangGraph memory to create a more intelligent and context-aware bakery assistant.
