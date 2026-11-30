
# Day 2 - AI Agents Training

## Overview

Day 2 focuses on connecting Large Language Models (LLMs) with Python applications using the OpenAI Python client and Groq API. The session introduces the basic steps required to create an AI-powered application and manage its responses.

The practical examples use the Sweet Crumbs Home Bakery as a case study to understand how an AI assistant can respond to customer queries.

## Learning Objectives

- Understand how to use the OpenAI Python client.
- Connect Python applications to the Groq API.
- Send messages to an LLM and receive responses.
- Understand the role of system and user messages.
- Learn how to provide business information to an AI assistant.
- Understand JSON serialization and deserialization.
- Learn the basics of conversation memory.
- Understand logging and error handling in AI applications.

## Concepts Covered

### 1. OpenAI Python Client

The OpenAI Python client provides a simple way to interact with language models through API calls. It can be used to send prompts and receive generated responses.

### 2. Groq API Integration

Groq provides access to supported language models through an API. The OpenAI-compatible client can be configured to send requests to the Groq API endpoint.

### 3. System and User Messages

System messages define the role, behaviour, and instructions of the assistant. User messages contain the questions or requests submitted by the user.

### 4. Business Facts and Pricing

Business information such as product details, prices, and availability can be stored in Python data structures. This information can be used to provide relevant responses to customer questions.

### 5. Menu and Order Management

Python dictionaries can be used to represent menu items and customer order details. This helps organize information in a structured format.

### 6. JSON Serialization and Deserialization

JSON is a lightweight data format used to exchange information.

- Serialization converts Python objects into JSON strings.
- Deserialization converts JSON strings back into Python objects.

### 7. Conversation Memory

Conversation memory helps an AI assistant maintain context from previous messages. By storing and sending conversation history, the assistant can respond more naturally during a conversation.

### 8. Logging

Logging records important events, errors, and information during program execution. It helps developers understand the behaviour of an application and identify problems.

### 9. Error Handling

Error handling helps manage unexpected situations such as API failures, network problems, and rate limits. It improves the reliability of an AI application.

## Practical Implementation

The practical tasks include:

- Connecting to the Groq API using the OpenAI Python client.
- Sending prompts to a language model.
- Creating a basic AI assistant for a bakery.
- Organizing menu and order information using Python dictionaries.
- Converting Python data into JSON format and back.
- Maintaining conversation history.
- Implementing logging and handling common API errors.

## Learning Outcome

By the end of Day 2, the learner understands how to connect an LLM with a Python application, manage structured business information, maintain conversation context, and handle common errors in an AI-powered application.

## Tools and Technologies

- Python
- Google Colab
- OpenAI Python Client
- Groq API
- JSON
