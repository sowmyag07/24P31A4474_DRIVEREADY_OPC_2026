
import os
import csv

from google.colab import userdata
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser


# Get Groq API key from Colab Secrets
os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")


# Initialize the language model
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.3
)


# System instructions for Sweet Crumbs Home Bakery
SYSTEM = """ROLE: You are the friendly assistant for Sweet Crumbs Home Bakery.

FACTS:
Plum cake Rs 500.
Chocolate cake Rs 650.
Cupcake Rs 80 each.
Orders need 24 hours' notice.
All cakes have eggless versions.

RULES:
Never promise a delivery time or place.
If it isn't in FACTS, say "I'll check with the owner."
Work out totals carefully.

FORMAT:
Under 50 words, friendly, English or Telugu matching the customer.
"""


# Create the chat prompt
prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM),
    MessagesPlaceholder("history"),
    ("human", "{question}")
])


# Create the LangChain chain
chain = prompt | llm | StrOutputParser()


# Conversation history
history = []


# Chatbot function
def ask(question: str) -> str:
    answer = chain.invoke({
        "history": history,
        "question": question
    })

    history.extend([
        ("human", question),
        ("ai", answer)
    ])

    return answer


# CSV testing function
def run_tests(path="test.csv"):
    with open(path, "r", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))

    passed = 0

    for row in rows:
        answer = chain.invoke({
            "history": [],
            "question": row["question"]
        })

        expected = row["must_include"].lower()
        ok = expected in answer.lower()

        if ok:
            passed += 1

        print(
            "PASS" if ok else "FAIL",
            "|",
            row["question"],
            "->",
            answer[:70]
        )

    total = len(rows)

    if total > 0:
        print(f"\n{passed}/{total} passed ({passed / total:.0%})")


# Run the chatbot and tests
if __name__ == "__main__":

    print(ask("Hi, I'm Ravi. Do you make eggless cakes?"))
    print(ask("What's my name?"))

    print("\nRunning chatbot tests...\n")

    if os.path.exists("test.csv"):
        run_tests()
    else:
        print("test.csv not found. Create the test.csv file to run tests.")
