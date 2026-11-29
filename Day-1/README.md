# DriveReady AI Agents – Day 1

## Practical: How LLMs Work and Your First API Call

### Objective
To understand the basics of Large Language Models (LLMs) and perform practical experiments using the Groq API in Google Colab.

## Practical 1: Temperature Comparison

Tested the same prompt, "Write a tagline for Sweet Crumbs," using temperatures 0.2 and 1.2.

**Observation:**
- Temperature 0.2 produced almost identical taglines.
- Temperature 1.2 produced more varied taglines.

**Conclusion:** Lower temperature gives more consistent responses, while higher temperature allows more variation and creativity.

## Practical 2: Hallucination Test

Removed the FACTS line from the system prompt and asked:

"Do you deliver to Kakinada?"

**Output:** "I'll check with the owner."

**Conclusion:** The assistant followed the instruction and avoided inventing delivery information.

## Practical 3: No Memory Test

Tested the model using separate API calls and then using conversation history in one API call.

**Observation:**
- The model did not remember the name Ravi when the messages were sent separately.
- When both messages were included in the same conversation history, it correctly answered "Ravi."

**Conclusion:** The model does not automatically remember previous API calls. Conversation history must be sent along with the request.

## Practical 4: Token Comparison

Asked the same question in English and Telugu.

| Language | Prompt Tokens |
|---|---:|
| English | 76 |
| Telugu | 85 |

**Conclusion:** In this test, the Telugu question used 9 more prompt tokens than the English question.

## Practical 5: My Own Business Assistant

Created an AI assistant for a Campus Stationery Shop.

**Business facts:**
- Notebooks – Rs. 50
- Pens – Rs. 10
- Pencils – Rs. 5
- Sells notebooks, pens, pencils, and files
- Located near the college entrance

**Rules:**
- Reply politely.
- Do not invent prices or products.
- If information is missing, say "I'll check with the shop owner."

**Test results:**
- Notebook price: Rs. 50 – Correct
- Pen availability and price: Rs. 10 – Correct
- School bags: Assistant did not invent availability and said it would check with the owner.

**Conclusion:** The assistant responded using the given business facts and followed the defined rules.

## Day 1 Learning Outcomes
- Understood how temperature affects AI responses.
- Learned how system prompts can help reduce hallucinations.
- Understood conversation history and memory in API calls.
- Compared token usage in English and Telugu.
- Built and tested an AI customer assistant using Groq API.

## Technologies Used
- Python
- Google Colab
