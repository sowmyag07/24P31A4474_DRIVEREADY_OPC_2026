# Day 3 – Sweet Crumbs Home Bakery Chatbot using LangChain

## Overview
Day 3 focuses on building a conversational AI chatbot for Sweet Crumbs Home Bakery using LangChain and Groq. The chatbot interacts with customers, answers bakery-related questions, and maintains conversation history to provide a more personalized experience.

This task introduces the use of LangChain components to create an organized and reusable chatbot application.

## Objectives
- Understand the basics of LangChain.
- Connect a Large Language Model (LLM) using Groq.
- Create structured prompts using ChatPromptTemplate.
- Maintain conversation history using MessagesPlaceholder.
- Convert model responses into readable text using StrOutputParser.
- Build a chatbot that remembers previous messages.
- Test chatbot responses using a CSV test file.

## Technologies Used
- Python
- LangChain
- LangChain-Groq
- Groq API
- ChatPromptTemplate
- MessagesPlaceholder
- StrOutputParser
- CSV

## Concepts Learned

### 1. LangChain
LangChain is a framework used to develop applications powered by Large Language Models. It helps connect prompts, language models, and output parsers into a single workflow.

### 2. ChatPromptTemplate
ChatPromptTemplate is used to create structured prompts for the chatbot. It defines the system instructions and the user's message.

### 3. MessagesPlaceholder
MessagesPlaceholder is used to insert conversation history into the prompt. It helps the chatbot understand previous messages in the conversation.

### 4. StrOutputParser
StrOutputParser converts the model's output into a simple text format that can be displayed to the user.

### 5. Conversation Memory
Conversation history is maintained so that the chatbot can remember earlier messages and respond based on the previous conversation.

## Practical Implementation
In this task, a Sweet Crumbs Home Bakery chatbot is developed using LangChain and Groq.

The chatbot:
- Answers questions about bakery products and services.
- Provides information about cakes and their prices.
- Maintains conversation history.
- Responds to customer questions in a friendly manner.
- Uses a structured prompt and output parser.

A CSV-based testing system is also used to evaluate chatbot responses by checking whether the expected information is present in the generated answers.

## Testing
The chatbot is tested using different customer questions.

The CSV test file contains:
- Customer questions
- Expected information in the response

The chatbot's answers are compared with the expected information, and the test results are used to calculate the score.

## Learning Outcomes
After completing this task, I learned how to:
- Build an LLM-powered chatbot using LangChain.
- Connect Groq with LangChain.
- Create structured prompts.
- Maintain conversation history.
- Use output parsers.
- Test chatbot responses using CSV-based test cases.

## Conclusion
Day 3 helped me understand how LangChain simplifies the development of conversational AI applications. By combining prompts, an LLM, conversation history, and output parsing, I developed a bakery chatbot that can interact with customers and remember previous messages.

This task provided practical experience in building and testing AI-powered chatbot applications.
