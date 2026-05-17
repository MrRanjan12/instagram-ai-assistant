import os
import requests
import time
import random
import json
from dotenv import load_dotenv

from app.services.ai import generate_smart_reply

# 🔐 Load ENV
load_dotenv("app/.env")

ACCESS_TOKEN = os.getenv("IG_ACCESS_TOKEN")
IG_USER_ID = os.getenv("IG_USER_ID")

if not ACCESS_TOKEN or not IG_USER_ID:
    print("❌ Missing Instagram credentials in .env")

# 🧪 MODES
USE_MOCK = False          # Fake data generator
SEND_TO_INSTAGRAM = True  # Real Instagram send toggle

# 🧠 Memory file (persistent)
MEMORY_FILE = "replied_messages.json"


# =========================
# 🧠 MEMORY SYSTEM
# =========================
def load_memory():
    try:
        with open(MEMORY_FILE, "r") as f:
            return set(json.load(f))
    except:
        return set()


def save_memory(memory_set):
    with open(MEMORY_FILE, "w") as f:
        json.dump(list(memory_set), f)


REPLIED_MESSAGES = load_memory()


# =========================
# 📥 GET MESSAGES
# =========================
def get_messages():

    if USE_MOCK:
        print("🧪 MOCK MODE ACTIVE")

        return {
            "data": [
                {
                    "messages": {
                        "data": [
                            {
                                "id": "test_1",
                                "message": "hey bro what do you do?",
                                "from": {"id": "user_123"},
                                "created_time": "2026-04-12T10:00:00+0000"
                            }
                        ]
                    }
                }
            ]
        }

    url = f"https://graph.facebook.com/v19.0/{IG_USER_ID}/conversations"

    params = {
        "fields": "messages{id,message,from,created_time}",
        "access_token": ACCESS_TOKEN
    }

    try:
        res = requests.get(url, params=params)
        data = res.json()

        if "error" in data:
            print("❌ META API ERROR:", data["error"]["message"])
            return {"data": []}

        return data

    except Exception as e:
        print("❌ REQUEST ERROR:", str(e))
        return {"data": []}


# =========================
# 📤 SEND MESSAGE
# =========================
def send_reply(user_id: str, message: str):

    print("🚨 SEND_REPLY CALLED")
    print("➡️ USER:", user_id)
    print("➡️ MESSAGE:", message)

    # 🧪 MOCK SEND
    if USE_MOCK:
        print(f"📤 MOCK SEND → {user_id}: {message}")
        return {"status": "mock_sent"}

    # 📤 REAL INSTAGRAM SEND
    if SEND_TO_INSTAGRAM:
        try:
            url = f"https://graph.facebook.com/v19.0/{IG_USER_ID}/messages"

            payload = {
                "recipient": {"id": user_id},
                "message": {"text": message},
                "access_token": ACCESS_TOKEN
            }

            res = requests.post(url, json=payload)
            data = res.json()

            print("📤 INSTAGRAM RESPONSE:", data)

            if "error" in data:
                print("❌ SEND FAILED:", data["error"]["message"])
                return False

            print("✅ SENT SUCCESSFULLY")
            return True

        except Exception as e:
            print("❌ SEND ERROR:", str(e))
            return False

    return False


# =========================
# 🤖 AUTO REPLY ENGINE
# =========================
def auto_reply():

    global REPLIED_MESSAGES

    print("🔥 AUTO_REPLY TRIGGERED")

    data = get_messages()

    if not data.get("data"):
        print("❌ No conversations found")
        return

    for convo in data["data"]:

        messages = convo.get("messages", {}).get("data", [])

        if not messages:
            continue

        # 🧠 sort latest first
        messages = sorted(
            messages,
            key=lambda x: x.get("created_time", ""),
            reverse=True
        )

        last_msg = messages[0]

        message_id = last_msg.get("id")
        user_id = last_msg.get("from", {}).get("id")
        text = last_msg.get("message", "")

        # 🚫 validation
        if not message_id or not text:
            continue

        if user_id == IG_USER_ID:
            continue

        if message_id in REPLIED_MESSAGES:
            continue

        print(f"👤 USER: {user_id} → {text}")

        # ⏳ human delay
        delay = random.randint(3, 8)
        print(f"⏳ Waiting {delay}s...")
        time.sleep(delay)

        # 🧠 AI reply
        reply = generate_smart_reply(user_id, text)

        print(f"🤖 AI REPLY: {reply}")

        # 📤 send
        send_reply(user_id, reply)

        # 💾 save memory
        REPLIED_MESSAGES.add(message_id)
        save_memory(REPLIED_MESSAGES)

        print("✅ DONE\n")