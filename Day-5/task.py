
# Day 5 - RAG FAQ + Agent Memory
# Sweet Crumbs Home Bakery

# Run in Google Colab:
# !pip install -q langchain langchain-groq langgraph chromadb gspread

import os
from typing import Literal

import chromadb
import gspread

from google.colab import userdata, auth
from google.auth import default

from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from pydantic import BaseModel, Field


# -----------------------------
# 1. API KEY AND LLM
# -----------------------------

os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.3
)


# -----------------------------
# 2. GOOGLE SHEETS SETUP
# -----------------------------

auth.authenticate_user()

creds, _ = default()
gc = gspread.authorize(creds)

# Open the existing sheet if it exists.
# Otherwise, create it.

try:
    sh = gc.open("Sweet Crumbs Orders")
    ws = sh.sheet1

except gspread.SpreadsheetNotFound:
    sh = gc.create("Sweet Crumbs Orders")
    ws = sh.sheet1

    ws.append_row([
        "name",
        "item",
        "qty",
        "date",
        "eggless",
        "total"
    ])

print("Google Sheet ready:", sh.url)


# -----------------------------
# 3. MENU AND OPENING HOURS
# -----------------------------

MENU = {
    "plum cake": 500,
    "chocolate cake": 650,
    "cupcake": 80
}

HOURS = {
    "monday": "9 am to 8 pm",
    "tuesday": "9 am to 8 pm",
    "wednesday": "9 am to 8 pm",
    "thursday": "9 am to 8 pm",
    "friday": "9 am to 8 pm",
    "saturday": "9 am to 8 pm",
    "sunday": "10 am to 6 pm"
}


# -----------------------------
# 4. ORDER VALIDATION
# -----------------------------

class Order(BaseModel):
    name: str = Field(
        description="Customer name"
    )

    item: Literal[
        "plum cake",
        "chocolate cake",
        "cupcake"
    ]

    qty: int = Field(
        ge=1,
        description="Quantity"
    )

    date: str = Field(
        description="Pickup date"
    )

    eggless: bool = Field(
        description="Whether the order is eggless"
    )


# -----------------------------
# 5. TOOL: GET PRICE
# -----------------------------

@tool
def get_price(item: str, qty: int = 1) -> str:
    """Get the total price for a bakery menu item."""

    item = item.lower().strip()

    if item not in MENU:
        return (
            f"'{item}' is not available. "
            f"Menu: {', '.join(MENU)}"
        )

    total = MENU[item] * qty

    return f"{qty} x {item} = Rs {total}"


# -----------------------------
# 6. TOOL: CHECK OPENING HOURS
# -----------------------------

@tool
def is_open(day: str) -> str:
    """Check bakery opening hours for a day."""

    day = day.lower().strip()

    if day not in HOURS:
        return "Please provide a valid day."

    return f"Open {HOURS[day]} on {day}."


# -----------------------------
# 7. TOOL: LOG ORDER
# -----------------------------

@tool
def log_order(
    name: str,
    item: str,
    qty: int,
    date: str,
    eggless: bool
) -> str:
    """Validate and save a confirmed order to Google Sheets."""

    try:
        order = Order(
            name=name,
            item=item.lower().strip(),
            qty=qty,
            date=date,
            eggless=eggless
        )

    except Exception as e:
        return f"Order validation failed: {e}"

    total = MENU[order.item] * order.qty

    ws.append_row([
        order.name,
        order.item,
        order.qty,
        order.date,
        "yes" if order.eggless else "no",
        total
    ])

    return (
        f"Order saved for {order.name}: "
        f"{order.qty} {order.item}, "
        f"pickup {order.date}, total Rs {total}."
    )


# -----------------------------
# 8. FAQ DATA FOR RAG
# -----------------------------

FAQS = {
    "delivery": (
        "We deliver within 5 km of the bakery. "
        "Delivery is Rs 50, free for orders above Rs 1,000."
    ),

    "payment": (
        "We accept UPI and cash. "
        "Orders above Rs 1,000 need a 50% advance by UPI."
    ),

    "cancellation": (
        "Cancellation is free up to 12 hours before pickup. "
        "After that, the advance is not refunded."
    ),

    "photo_cake": (
        "Photo cakes and custom designs need 48 hours' notice."
    ),

    "notice": (
        "Regular orders need 24 hours' notice."
    ),

    "eggless": (
        "All our cakes have eggless versions at the same price."
    ),

    "allergens": (
        "Plum cake contains nuts and dried fruit. "
        "Cupcakes and chocolate cake are nut-free."
    ),

    "storage": (
        "Keep cakes in the fridge and eat them within 3 days."
    ),

    "message": (
        "A message on the cake is free, up to 20 letters."
    ),

    "candles": (
        "Candles are free with every cake."
    ),

    "discounts": (
        "Bulk-order discounts need the owner's approval."
    ),

    "pickup": (
        "Pickup is during opening hours: "
        "Monday to Saturday 9 am to 8 pm, "
        "Sunday 10 am to 6 pm."
    )
}


# -----------------------------
# 9. STORE FAQS IN CHROMADB
# -----------------------------

client = chromadb.Client()

faq = client.get_or_create_collection(
    name="sweet_crumbs_faq"
)

faq.upsert(
    ids=list(FAQS.keys()),
    documents=list(FAQS.values())
)

print(faq.count(), "FAQ facts stored")


# -----------------------------
# 10. TOOL: SEARCH FAQ
# -----------------------------

@tool
def search_faq(question: str) -> str:
    """Search bakery policies and FAQs about delivery, payment,
    cancellation, allergens, storage, custom cakes, candles,
    messages and other bakery rules.
    Use this for policy questions, not prices or opening hours."""

    results = faq.query(
        query_texts=[question],
        n_results=3
    )

    documents = results["documents"][0]

    if not documents:
        return "No matching bakery policy was found."

    return "\n".join(documents)


# -----------------------------
# 11. SYSTEM PROMPT
# -----------------------------

SYSTEM = """
ROLE:
You are the friendly assistant for Sweet Crumbs Home Bakery.

RULES:
Use get_price for prices and is_open for opening hours.
Never guess prices or timings.

For any policy question, use search_faq.
Answer policy questions ONLY from the information returned
by search_faq.

If the answer is not found, say:
"I'll check with the owner."

Before log_order, make sure you have:
customer name, item, quantity and pickup date.
Ask for missing information.

After saving an order, read it back with the total.

FORMAT:
Under 60 words.
Friendly.
Reply in English or Telugu matching the customer.
"""


# -----------------------------
# 12. CREATE AGENT WITH MEMORY
# -----------------------------

memory = InMemorySaver()

agent = create_agent(
    model=llm,
    tools=[
        get_price,
        is_open,
        log_order,
        search_faq
    ],
    system_prompt=SYSTEM,
    checkpointer=memory
)


# -----------------------------
# 13. CHAT WITH THREAD MEMORY
# -----------------------------

def chat(thread_id: str, text: str) -> str:
    """Chat with the agent using a conversation thread ID."""

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    try:
        result = agent.invoke(
            {
                "messages": [
                    {
                        "role": "user",
                        "content": text
                    }
                ]
            },
            config
        )

        return result["messages"][-1].content

    except Exception as e:
        print("Agent error:", e)

        return (
            "Sorry, I'm a little busy. "
            "Please try again in a minute."
        )


# -----------------------------
# 14. TEST THE AGENT
# -----------------------------

print(
    chat(
        "ravi",
        "Hi, I'm Ravi. Do you deliver? "
        "My order is about Rs 1300."
    )
)

print(
    chat(
        "ravi",
        "Does the plum cake have nuts?"
    )
)

print(
    chat(
        "sravani",
        "Can I cancel tomorrow morning "
        "if I pick up tomorrow evening?"
    )
)

print(
    chat(
        "ravi",
        "What's my name, and will I pay for delivery?"
    )
)
