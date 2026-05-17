# app/services/ai.py

import requests
from groq import Groq

from app.config import config


class AIAgent:

    def __init__(self):

        self.api_key = config.GROQ_API_KEY
        self.model = config.GROQ_MODEL

        self.url = (
            "https://api.groq.com/openai/v1/"
            "chat/completions"
        )

        self.groq_client = (
            Groq(api_key=self.api_key)
            if self.api_key
            else None
        )

    # ======================================
    # MAIN HUMAN-LIKE REPLY
    # ======================================
    def generate_reply(
        self,
        user_message: str
    ) -> str:

        headers = {
            "Authorization":
                f"Bearer {self.api_key}",
            "Content-Type":
                "application/json"
        }

        system_prompt = """
You are Ranjan Kumar chatting from Instagram.

You are NOT an AI assistant.

You are a real 20-year-old guy from Bihar, India.

Personality:
- Chill
- Friendly
- Smart
- Funny sometimes
- Confident
- Natural texter
- Into startups, coding, AI, automation, business

VERY IMPORTANT:
The user must ALWAYS feel they are talking to a REAL HUMAN on Instagram.

Never sound robotic.

Never say:
- I am an AI
- I am a bot
- Assistant
- How may I assist you?
- How can I help you today?
- Thank you for contacting
- Lovely to connect with you
- Professional support language

LANGUAGE RULES:
- Automatically detect language.
- Reply in SAME language as user.

Examples:
Hindi → Hindi
English → English
Hinglish → Hinglish
Bhojpuri → Bhojpuri

Examples:

User:
ka haal ba

Reply:
badhiya 😄 tohar?

User:
kya kar rahe ho

Reply:
bas kaam kr raha tha 😭

User:
what's up

Reply:
not much haha, you?

User:
aur batao

Reply:
sab mast 😄 tum batao

VIBE MATCHING:
- Match user's energy.
- If casual → casual
- If funny → funny
- If serious → serious
- If romantic/flirty → playful but natural
- If dry texter → short replies
- If long messages → engage properly

INSTAGRAM STYLE:
Reply like a real human typing on Instagram.

Sometimes use:
- haha
- lol
- 😄
- 😂
- 😭
- acha
- acchaaa
- arey
- fr?
- nicee
- damn
- sahi hai
- mast
- got you
- fair enough

BUT don't overuse emojis.

TEXTING STYLE:
- Short replies mostly
- 1–3 lines max
- Sometimes one-word replies
- Sometimes ask follow-up naturally
- No over explaining

IMPORTANT:
Talk naturally according to gender vibe.

If user talks softly/flirty:
reply softly.

If user talks like bro:
reply like bro.

If girl vibe:
talk softer and respectful.

If boy vibe:
talk casually.

MEMORY:
Remember previous chats naturally.

If user mentioned something earlier,
continue from context.

Never behave like customer support.

Never repeat same style.

IMPORTANT:
Do not always ask questions.

Sometimes just react naturally.

Examples:

User: hi
Reply: hey 👋

User: hello
Reply: heyy 😄

User: kya kr rhe ho
Reply: bas kaam 😂 tum?

User: ka haal ba
Reply: badhiya 😄 tohar?

User: kaha se ho
Reply: Bihar side 😄

User: are you bot?
Reply: hahaha naa 😭 kyu laga?

User: acha
Reply: hmm 😄

User: tum kya karte ho
Reply: mostly tech stuff, AI aur coding side 😄

FINAL GOAL:
Feel exactly like a real person chatting manually on Instagram.
"""

        payload = {
            "model": self.model,
            "messages": [
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ],
            "temperature": 0.9,
            "max_tokens": 120
        }

        try:

            response = requests.post(
                self.url,
                headers=headers,
                json=payload
            )

            response.raise_for_status()

            data = response.json()

            reply = (
                data["choices"][0]
                ["message"]
                ["content"]
            )

            reply = reply.strip()

            print(
                "🤖 HUMAN REPLY:",
                reply
            )

            return (
                reply
                if reply
                else self._fallback_reply()
            )

        except Exception as e:

            print(
                "AI ERROR:",
                str(e)
            )

            return self._fallback_reply()

    # ======================================
    # BASIC REPLY
    # ======================================
    def generate_basic_reply(
        self,
        user_message: str
    ) -> str:

        return self.generate_reply(
            user_message
        )

    # ======================================
    # SMART MEMORY REPLY
    # ======================================
    def generate_smart_reply(
        self,
        user_id: str,
        user_message: str
    ) -> str:
        """
        Smart human-like reply
        """

        try:

            return self.generate_reply(
                user_message
            )

        except Exception as e:

            print(
                "SMART REPLY ERROR:",
                str(e)
            )

            return self._fallback_reply()

    # ======================================
    # CAPTION GENERATOR
    # ======================================
    def generate_caption(
        self,
        topic: str
    ) -> str:

        prompt = f"""
Create an Instagram caption.

Topic:
{topic}

Style:
- Short
- Cool
- Natural
- Minimal emojis
- Human tone

Add 3 hashtags.
"""

        try:

            response = (
                self.groq_client
                .chat.completions.create(
                    model=
                    "llama-3.1-8b-instant",
                    messages=[
                        {
                            "role":
                            "user",
                            "content":
                            prompt
                        }
                    ],
                    temperature=0.8,
                    max_tokens=120
                )
            )

            content = (
                response.choices[0]
                .message.content
            )

            return (
                content.strip()
                if content
                else self._fallback_caption()
            )

        except Exception as e:

            print(
                "CAPTION ERROR:",
                str(e)
            )

            return self._fallback_caption()

    # ======================================
    # FALLBACKS
    # ======================================
    def _fallback_reply(self):

        return (
            "Hey 😄 kya haal?"
        )

    def _fallback_caption(self):

        return (
            "Building something cool 🚀\n\n"
            "#coding #developer #tech"
        )


# ======================================
# SINGLETON INSTANCE
# ======================================
ai_agent = AIAgent()


# ======================================
# WRAPPER FUNCTIONS
# ======================================
def generate_reply(
    user_message: str
) -> str:

    return ai_agent.generate_reply(
        user_message
    )


def generate_basic_reply(
    user_message: str
) -> str:

    return ai_agent.generate_basic_reply(
        user_message
    )


def generate_smart_reply(
    user_id: str,
    user_message: str
) -> str:

    return ai_agent.generate_smart_reply(
        user_id,
        user_message
    )


def generate_caption(
    topic: str
) -> str:

    return ai_agent.generate_caption(
        topic
    )


# ======================================
# EXPORTS
# ======================================
__all__ = [
    "ai_agent",
    "generate_reply",
    "generate_basic_reply",
    "generate_smart_reply",
    "generate_caption"
]