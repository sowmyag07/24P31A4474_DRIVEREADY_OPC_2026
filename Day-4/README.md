# Day 4 – AI Agent with Tools and Google Sheets

## Objective
To build an AI-powered bakery order assistant using LangChain, Groq, and Google Sheets. The agent uses tools to check prices, opening hours, and save customer orders.

## Task Description
In this task, an AI agent is developed for Sweet Crumbs Home Bakery. The agent interacts with customers, answers bakery-related questions, and helps them place cake orders.

The agent uses different tools to perform specific tasks and stores confirmed customer orders in a Google Sheet.

## Concepts Covered
- AI Agents
- LangChain Tools
- ChatGroq
- Pydantic
- Structured Data Validation
- Google Sheets Integration
- Conversation History
- Tool Calling

## Implementation
The bakery assistant is implemented using Python and LangChain.

The following tools are created:

1. **get_price:** Calculates the total price for a bakery item and quantity.
2. **is_open:** Checks the bakery's opening hours for a particular day.
3. **log_order:** Validates and saves customer order details to Google Sheets.

Pydantic is used to validate the order details, including customer name, item, quantity, pickup date, and eggless preference.

The AI agent uses these tools to respond to customer requests and manage orders.

## Google Sheets Integration
Google Sheets is connected using the gspread library.

A spreadsheet named "Sweet Crumbs Orders" is created to store customer order details such as:
- Customer name
- Bakery item
- Quantity
- Pickup date
- Eggless preference
- Total price

## Learning Outcome
Through this task, I learned how to:
- Create an AI agent using LangChain.
- Define and use tools in an AI agent.
- Validate structured data using Pydantic.
- Connect Google Sheets with Python.
- Save customer orders automatically.
- Maintain conversation history in an AI agent.

## Conclusion
This task helped me understand how AI agents can use tools to perform real-world actions. By integrating LangChain, Groq, Pydantic, and Google Sheets, I developed a bakery order assistant that can check prices, verify opening hours, and record customer orders.
