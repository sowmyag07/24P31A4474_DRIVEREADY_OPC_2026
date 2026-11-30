# Day 3 – LangChain Chatbot

## Objective
To build a conversational AI chatbot for Sweet Crumbs Home Bakery using LangChain and Groq. The chatbot maintains conversation history and provides responses based on previous messages.

## Task Description
In this task, a bakery chatbot is developed using LangChain components. The chatbot interacts with customers, answers questions about bakery products, and remembers the conversation context.

The chatbot uses a structured prompt, a language model, and an output parser to generate responses.

## Concepts Covered
- LangChain
- ChatPromptTemplate
- MessagesPlaceholder
- StrOutputParser
- Conversation History
- ChatGroq
- CSV-based Testing

## Implementation
The chatbot is implemented using Python and LangChain.

The following components are used:

1. **ChatPromptTemplate:** Creates a structured prompt with system instructions and user messages.
2. **MessagesPlaceholder:** Adds previous conversation messages to the prompt.
3. **ChatGroq:** Connects the chatbot to the Groq language model.
4. **StrOutputParser:** Converts the model response into readable text.
5. **Conversation History:** Stores previous messages to maintain context.

## Testing
The chatbot is tested using customer questions related to the bakery.

A CSV test file is used to check chatbot responses against expected information. The test results are used to evaluate the chatbot's performance.

## Learning Outcome
Through this task, I learned how to:
- Build a chatbot using LangChain.
- Connect Groq with LangChain.
- Create structured prompts.
- Maintain conversation history.
- Parse LLM responses.
- Test chatbot responses using CSV test cases.

## Conclusion
This task helped me understand how LangChain can be used to develop conversational AI applications. I gained practical experience in building a chatbot with conversation history and testing its responses.
