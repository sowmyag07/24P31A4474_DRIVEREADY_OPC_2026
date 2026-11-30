
# Day 2 - AI Agents Training
# Sweet Crumbs Home Bakery Assistant

import os
import json
import logging
import functools

from openai import OpenAI, RateLimitError, APIConnectionError


# -------------------------------
# 1. Configure logging
# -------------------------------

logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)


# -------------------------------
# 2. Connect to Groq API
# -------------------------------

# Set GROQ_API_KEY in your environment before running.
# In Google Colab, you can retrieve it from Colab Secrets.

from google.colab import userdata

client = OpenAI(
    api_key=userdata.get("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)

MODEL = "openai/gpt-oss-120b"


# -------------------------------
# 3. Bakery menu
# -------------------------------

MENU = {
    "plum cake": 500,
    "chocolate cake": 650,
    "cupcake": 80
}


# -------------------------------
# 4. Customer order
# -------------------------------

order = {
    "name": "Ravi",
    "item": "plum cake",
    "qty": 2,
    "eggless": True
}


# -------------------------------
# 5. Calculate order price
# -------------------------------

def get_price(item: str, qty: int = 1) -> int:
    item = item.lower().strip()

    if item not in MENU:
        raise ValueError("Item is not available on the menu.")

    if qty <= 0:
        raise ValueError("Quantity must be greater than zero.")

    return MENU[item] * qty


# -------------------------------
# 6. JSON serialization
# -------------------------------

order_json = json.dumps(order)
order_data = json.loads(order_json)

logging.info("Order converted to JSON successfully")


# -------------------------------
# 7. System prompt
# -------------------------------

SYSTEM = f"""
ROLE:
You are the friendly assistant for Sweet Crumbs Home Bakery.

FACTS:
Menu and prices in rupees:
{json.dumps(MENU)}

Orders need 24 hours' notice.
All cakes have eggless versions.

RULES:
Never promise a delivery time.
If the answer is not in the facts,
say "I'll check with the owner."

Remember the customer's name and order during the chat.

FORMAT:
Reply under 50 words.
Be friendly.
Use English or Telugu matching the customer.
"""


# -------------------------------
# 8. Logging decorator
# -------------------------------

def log_call(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)

        logging.info(
            "%s completed successfully",
            func.__name__
        )

        return result

    return wrapper


@log_call
def logged_get_price(item: str, qty: int = 1) -> int:
    return get_price(item, qty)


# -------------------------------
# 9. Conversation history
# -------------------------------

history = [
    {
        "role": "system",
        "content": SYSTEM
    }
]

MAX_TURNS = 8


# -------------------------------
# 10. Chat function
# -------------------------------

def chat(user_text: str) -> str:

    history.append({
        "role": "user",
        "content": user_text
    })

    recent_messages = (
        [history[0]]
        + history[1:][-MAX_TURNS:]
    )

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=recent_messages,
            temperature=0.3
        )

        reply = response.choices[0].message.content

    except RateLimitError:
        reply = (
            "We're a little busy. "
            "Please try again in a minute."
        )

    except APIConnectionError:
        reply = (
            "I can't reach the server right now. "
            "Please try again shortly."
        )

    history.append({
        "role": "assistant",
        "content": reply
    })

    return reply


# -------------------------------
# 11. Interactive chatbot
# -------------------------------

if __name__ == "__main__":

    print("Welcome to Sweet Crumbs Home Bakery!")
    print("Type 'bye' to exit.\n")

    while True:

        user_text = input("You: ")

        if user_text.lower().strip() in (
            "bye", "exit", "quit"
        ):
            print("Bot: Thank you for visiting Sweet Crumbs!")
            break

        print("Bot:", chat(user_text))
