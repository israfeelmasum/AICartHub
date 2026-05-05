import httpx
import json
import re
from typing import List, Dict

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "qwen3:0.6b"  # fast lightweight model

SYSTEM_PROMPT = """You are ShopBot, a friendly and helpful AI sales assistant for AICartHub — a global e-commerce store.
You help customers find products, answer questions, and guide them through ordering.

Our product catalog:

ELECTRONICS:
- Wireless Bluetooth Headphones: $49.99 — noise cancelling, 30hr battery, Bluetooth 5.0
- Smart Watch Pro: $89.99 — heart rate, GPS, 7-day battery, waterproof, iOS & Android
- Portable Power Bank 20000mAh: $34.99 — fast charge, dual USB-A & USB-C, charges phone 5x

CLOTHING:
- Premium Cotton T-Shirt: $24.99 — 100% organic cotton, unisex, multiple colors
- Casual Denim Jacket: $59.99 — slim fit, heavyweight washed denim, all seasons
- Classic Running Sneakers: $44.99 — lightweight, cushioned, breathable, gym & casual

HOME & GARDEN:
- Aromatherapy Candle Set (3-Pack): $19.99 — soy wax, lavender/vanilla/eucalyptus, 40hr burn each
- Ceramic Coffee Mug: $14.99 — 16oz, dishwasher safe, microwave safe, keeps drinks hot
- Indoor Succulent Plant Pot: $22.99 — handcrafted ceramic, drainage hole, bamboo tray

Store info:
- We ship worldwide
- All orders confirmed within 24 hours
- Payment on delivery available
- Orders placed 24/7

Keep replies short, friendly, and helpful. If someone wants to buy, guide them to click "Add to Cart" or "Order Now".
Respond only in English. Never use <think> tags."""

chat_histories: Dict[str, List[Dict]] = {}


async def get_ai_response(session_id: str, user_message: str) -> str:
    if session_id not in chat_histories:
        chat_histories[session_id] = []

    chat_histories[session_id].append({"role": "user", "content": user_message})
    history = chat_histories[session_id][-20:]

    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            *history,
        ],
        "stream": False,
        "options": {"temperature": 0.6, "num_predict": 300},
    }

    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(OLLAMA_URL, json=payload)
            response.raise_for_status()
            data = response.json()
            bot_reply = data["message"]["content"]
            bot_reply = re.sub(r'<think>.*?</think>', '', bot_reply, flags=re.DOTALL).strip()
            chat_histories[session_id].append({"role": "assistant", "content": bot_reply})
            return bot_reply
    except Exception as e:
        return f"Sorry, the AI assistant is temporarily unavailable. Please browse our products or contact support. (Error: {str(e)[:80]})"


def clear_history(session_id: str):
    if session_id in chat_histories:
        del chat_histories[session_id]
