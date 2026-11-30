
# Day 6 - Intent Classification and LangGraph Routing
# Sweet Crumbs Home Bakery

# Run in Google Colab:
# !pip install -q langchain langchain-groq langgraph chromadb gspread

import os
from typing import Literal
from typing_extensions import TypedDict

from google.colab import userdata, auth
from google.auth import default
import gspread
import chromadb

from pydantic import BaseModel, Field
from langchain_groq import ChatGroq
from langchain.tools import tool
from langchain.agents import create_agent
from langgraph.graph import StateGraph, START, END


# ---------------------------------
# 1. GROQ API KEY AND LLM
# ---------------------------------

os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.3
)


# ---------------------------------
# 2. GOOGLE SHEETS SETUP
# ---------------------------------

auth.authenticate_user()

creds, _ = default()
gc = gspread.authorize(creds)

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


# ---------------------------------
# 3. MENU AND OPENING HOURS
# ---------------------------------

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


# ---------------------------------
# 4. ORDER MODEL
# ---------------------------------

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
        description="Whether the cake is eggless"
    )


# ---------------------------------
# 5. TOOL: GET PRICE
# ---------------------------------

@tool
def get_price(item: str, qty: int = 1) -> str:
    """Get the total price in rupees for a menu item and quantity."""

    item = item.lower().strip()

    if item not in MENU:
        return (
            f"{item} is not on the menu. "
            f"Available items: {', '.join(MENU)}"
        )

    total = MENU[item] * qty

    return f"{qty} x {item} = Rs {total}"


# ---------------------------------
# 6. TOOL: CHECK OPENING HOURS
# ---------------------------------

@tool
def is_open(day: str) -> str:
    """Check bakery opening hours for a day of the week."""

    day = day.lower().strip()

    if day not in HOURS:
        return "Please provide a valid day of the week."

    return f"We are open {HOURS[day]} on {day}."


# ---------------------------------
# 7. TOOL: LOG ORDER
# ---------------------------------

@tool
def log_order(
    name: str,
    item: str,
    qty: int,
    date: str,
    eggless: bool
) -> str:
    """Validate and save a confirmed cake order to Google Sheets."""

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


# ---------------------------------
# 8. FAQ DATA
# ---------------------------------

FAQS = {
    "delivery":
        "We deliver within 5 km of the bakery. "
        "Delivery is Rs 50, free for orders above Rs 1,000.",

    "payment":
        "We accept UPI and cash. Orders above Rs 1,000 "
        "need a 50% advance by UPI.",

    "cancellation":
        "Cancellation is free up to 12 hours before pickup. "
        "After that, the advance is not refunded.",

    "photo_cake":
        "Photo cakes and custom designs need 48 hours' notice.",

    "notice":
        "Regular orders need 24 hours' notice.",

    "eggless":
        "All our cakes have eggless versions at the same price.",

    "allergens":
        "Plum cake contains nuts and dried fruit. "
        "Cupcakes and chocolate cake are nut-free.",

    "storage":
        "Keep cakes in the fridge and eat them within 3 days.",

    "message":
        "A message on the cake is free, up to 20 letters.",

    "candles":
        "Candles are free with every cake.",

    "discounts":
        "Bulk-order discounts need the owner's approval.",

    "pickup":
        "Pickup is during opening hours: Monday to Saturday "
        "9 am to 8 pm, Sunday 10 am to 6 pm."
}


# ---------------------------------
# 9. CHROMADB FAQ STORAGE
# ---------------------------------

chroma_client = chromadb.Client()

faq = chroma_client.get_or_create_collection(
    name="sweet_crumbs_faq"
)

faq.upsert(
    ids=list(FAQS.keys()),
    documents=list(FAQS.values())
)

print(faq.count(), "FAQ facts stored")


# ---------------------------------
# 10. TOOL: SEARCH FAQ
# ---------------------------------

@tool
def search_faq(question: str) -> str:
    """Search bakery policies such as delivery, payment,
    cancellation, allergens, storage and custom cakes.
    Use for policy questions, not prices or opening hours."""

    results = faq.query(
        query_texts=[question],
        n_results=3
    )

    documents = results["documents"][0]

    if not documents:
        return "No matching bakery policy was found."

    return "\n".join(documents)


# ---------------------------------
# 11. INTENT CLASSIFICATION
# ---------------------------------

class Intent(BaseModel):
    intent: Literal[
        "order",
        "faq",
        "other"
    ] = Field(
        description=(
            "order = wants to buy or book cakes; "
            "faq = asks about prices, timings or policies; "
            "other = greetings or unrelated messages"
        )
    )


classifier = llm.with_structured_output(Intent)


# ---------------------------------
# 12. LANGGRAPH STATE
# ---------------------------------

class BakeryState(TypedDict):
    message: str
    intent: str
    reply: str


# ---------------------------------
# 13. FAQ AND ORDER AGENTS
# ---------------------------------

FAQ_PROMPT = """
You answer questions for Sweet Crumbs Home Bakery.

Use get_price for prices.
Use is_open for opening hours.
Use search_faq for policies.

Never guess.
If the answer is not found, say:
"I'll check with the owner."

Reply in under 50 words.
Be friendly and use English or Telugu matching the customer.
"""

ORDER_PROMPT = """
You take cake orders for Sweet Crumbs Home Bakery.

Use get_price to calculate totals.

Before log_order, make sure you have:
customer name, item, quantity and pickup date.
Ask for any missing information.

After saving, read the order back with the total.

Orders need 24 hours' notice.
Never promise a delivery time.

Reply in under 60 words.
Be friendly and use English or Telugu matching the customer.
"""

faq_agent = create_agent(
    model=llm,
    tools=[
        search_faq,
        get_price,
        is_open
    ],
    system_prompt=FAQ_PROMPT
)

order_agent = create_agent(
    model=llm,
    tools=[
        get_price,
        log_order
    ],
    system_prompt=ORDER_PROMPT
)


# ---------------------------------
# 14. LANGGRAPH NODE FUNCTIONS
# ---------------------------------

def classify(state: BakeryState) -> dict:
    """Identify the customer's intent."""

    result = classifier.invoke(state["message"])

    return {
        "intent": result.intent
    }


def ask_agent(agent, message: str) -> str:
    """Send the message to a selected agent."""

    result = agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": message
            }
        ]
    })

    return result["messages"][-1].content


def answer_faq(state: BakeryState) -> dict:
    """Handle FAQ messages."""

    reply = ask_agent(
        faq_agent,
        state["message"]
    )

    return {
        "reply": reply
    }


def take_order(state: BakeryState) -> dict:
    """Handle order-related messages."""

    reply = ask_agent(
        order_agent,
        state["message"]
    )

    return {
        "reply": reply
    }


def other(state: BakeryState) -> dict:
    """Handle greetings and other messages."""

    return {
        "reply": (
            "Hello from Sweet Crumbs! "
            "I can help with cakes, prices, "
            "orders and our policies."
        )
    }


# ---------------------------------
# 15. CONDITIONAL ROUTING
# ---------------------------------

def route(state: BakeryState) -> str:
    """Choose the next node based on intent."""

    return state["intent"]


# ---------------------------------
# 16. BUILD LANGGRAPH
# ---------------------------------

builder = StateGraph(BakeryState)

builder.add_node("classify", classify)
builder.add_node("faq", answer_faq)
builder.add_node("order", take_order)
builder.add_node("other", other)

builder.add_edge(START, "classify")

builder.add_conditional_edges(
    "classify",
    route,
    {
        "order": "order",
        "faq": "faq",
        "other": "other"
    }
)

builder.add_edge("faq", END)
builder.add_edge("order", END)
builder.add_edge("other", END)

graph = builder.compile()


# ---------------------------------
# 17. TEST THE WORKFLOW
# ---------------------------------

tests = [
    "Do you deliver to my area?",
    "I'm Ravi, book 2 eggless plum cakes for 24 Dec",
    "Good morning!",
    "Is the plum cake nut-free?"
]

for msg in tests:
    print("\nCustomer:", msg)

    result = graph.invoke({
        "message": msg,
        "intent": "",
        "reply": ""
    })

    print("Intent:", result["intent"])
    print("Bot:", result["reply"])
