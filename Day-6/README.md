# Day 6 – Intent Classification and LangGraph Routing

## Objective
To build an AI-powered bakery assistant that identifies customer intent and routes the message to the appropriate agent using LangGraph.

## Task Description
In Day 6, the Sweet Crumbs Home Bakery chatbot is improved by introducing intent classification and workflow routing.

The chatbot classifies customer messages into three categories:

- **Order:** Customers who want to place or book a cake order.
- **FAQ:** Customers who ask about prices, timings, delivery or bakery policies.
- **Other:** Greetings or messages unrelated to bakery orders and FAQs.

Based on the identified intent, the message is routed to the appropriate agent.

## Concepts Covered

- Intent Classification
- Structured Output using Pydantic
- LangGraph StateGraph
- Conditional Edges
- Workflow Routing
- AI Agents
- State Management
- Graph Compilation and Execution

## Implementation

### 1. Intent Classification
A structured output model is created using Pydantic to classify customer messages into order, FAQ or other categories.

### 2. State Definition
A `BakeryState` is created using `TypedDict` to store:

- Customer message
- Classified intent
- Agent response

### 3. Agent Creation
Two specialized agents are created:

- **FAQ Agent:** Answers questions using bakery policies, prices and opening hours.
- **Order Agent:** Helps customers place cake orders and logs confirmed orders.

### 4. LangGraph Workflow
A StateGraph is created with the following nodes:

- `classify`
- `faq`
- `order`
- `other`

The classifier identifies the intent and conditional edges route the message to the correct node.

### 5. Graph Execution
The graph is compiled and executed using customer messages. The workflow can also be streamed to observe each step of execution.

## Workflow

Customer Message → Intent Classification → Conditional Routing → FAQ Agent / Order Agent / Other Response → Final Reply

## Learning Outcome
This task demonstrates how to create a multi-agent workflow using LangGraph. It helps understand how structured output, state management and conditional routing can be used to build an organized AI application.

## Conclusion
Day 6 successfully demonstrates an intent-based bakery assistant that routes customer messages to specialized agents, improving the organization and functionality of the chatbot.
