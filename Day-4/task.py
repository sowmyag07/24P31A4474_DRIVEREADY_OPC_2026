
# Day 4 - AI Agent with Tools and Google Sheets
# Sweet Crumbs Home Bakery

# Install in Google Colab:
# !pip install -q langchain langchain-groq gspread

import os
from typing import Literal

from google.colab import userdata, auth
from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain.agents import create_agent
from pydantic import BaseModel, Field

import gspread
from google.auth import default


# -----------------------------
# 1. API KEY AND MODEL
# -----------------------------

os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    max_retries=3
)


# -----------------------------
# 2. GOOGLE SHEETS SETUP
# -----------------------------

auth.authenticate_user()

creds, _ = default()
gc = gspread.authorize(creds)

# Run this only once to create the spreadsheet.
sh = gc.create("Sweet Crumbs Orders")

# When running again, use this instead:
# sh = gc.open("Sweet Crumbs Orders")

ws = sh.sheet1

ws.append_row([
    "name",
    "item",
    "qty",
    "date",
    "eggless",
    "total"
])

print("Sheet ready:", sh.url)


# -----------------------------
# 3. BAKERY MENU AND HOURS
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
    """A cake order taken from a customer's chat message."""

    name: str = Field(
        description="Customer's first name"
    )

    item: Literal[
        "plum cake",
        "chocolate cake",
        "cupcake"
    ] = Field(description="Menu item")

    qty: int = Field(
        description="How many",
        ge=1
    )

    date: str = Field(
        description="Pickup date as the customer said it"
    )

    eggless: bool = Field(
        description="True if the customer asked for eggless"
    )


# -----------------------------
# 5. TOOL: GET PRICE
# -----------------------------

@tool
def get_price(item: str, qty: int = 1) -> str:
    """Get the total price in rupees for a quantity of one menu item."""

    price = MENU.get(item.lower().strip())

    if price is None:
        return (
            f"'{item}' is not on the menu. "
            f"We have: {', '.join(MENU)}."
        )

    return f"{qty} x {item} = Rs {price * qty}"


# -----------------------------
# 6. TOOL: CHECK OPENING HOURS
# -----------------------------

@tool
def is_open(day: str) -> str:
    """Check the bakery's opening hours for a day of the week."""

    hours = HOURS.get(day.lower().strip())

    if hours:
        return f"Open {hours} on {day}."

    return f"'{day}' is not a day of the week."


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
    """Save a confirmed cake order to the Orders sheet."""

    try:
        order = Order(
            name=name,
            item=item.lower().strip(),
            qty=qty,
            date=date,
            eggless=eggless
        )

    except Exception as e:
        return (
            f"Could not save the order: {e}. "
            "Ask the customer to correct it."
        )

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
        f"Saved: {order.qty} x {order.item} "
        f"for {order.name} on {order.date}, "
        f"Rs {total}."
    )


# -----------------------------
# 8. AI AGENT SYSTEM PROMPT
# -----------------------------

SYSTEM = """
ROLE: You are the friendly order assistant for
Sweet Crumbs Home Bakery.

FACTS:
Orders need 24 hours' notice.
All cakes have eggless versions.

RULES:
Always use get_price for prices and is_open for timings.
Never guess them.

Before log_order, make sure you have:
name, item, quantity and pickup date.
Ask the customer if anything is missing.

After saving, read the order back with the total.

FORMAT:
Under 60 words, friendly, English or Telugu
matching the customer.
"""


# -----------------------------
# 9. CREATE AI AGENT
# -----------------------------

agent = create_agent(
    model=llm,
    tools=[
        get_price,
        is_open,
        log_order
    ],
    system_prompt=SYSTEM
)


# -----------------------------
# 10. CHAT WITH MEMORY
# -----------------------------

history = []

def chat(text: str) -> str:
    global history

    try:
        result = agent.invoke({
            "messages": history + [
                {
                    "role": "user",
                    "content": text
                }
            ]
        })

        history = result["messages"]

        return history[-1].content

    except Exception as e:
        print("Agent error:", e)

        return (
            "Sorry, I'm a little busy. "
            "Please try again in a minute."
        )


# -----------------------------
# 11. TEST THE AI AGENT
# -----------------------------

print(
    chat(
        "Are you open on Sunday? "
        "How much are 2 chocolate cakes?"
    )
)

print(
    chat(
        "I'm Ravi. Please book 2 eggless "
        "chocolate cakes for 24 Dec."
    )
)

# Check your Google Sheet to see the saved order.
