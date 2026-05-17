from fastapi import (
    APIRouter,
    Request,
    Query
)

from fastapi.responses import (
    PlainTextResponse
)

import asyncio
import random
import time

from app.config import config
from app.services.instagram import (
    instagram_api
)
from app.services.ai import (
    ai_agent
)

router = APIRouter()

# =====================================
# MESSAGE DEDUP CACHE
# Prevent duplicate replies
# =====================================
processed_messages = {}

# Keep IDs for 5 minutes
MESSAGE_EXPIRY_SECONDS = 300


# =====================================
# CLEAN OLD MESSAGE IDS
# =====================================
def cleanup_old_messages():

    current_time = time.time()

    expired = []

    for mid, timestamp in (
        processed_messages.items()
    ):

        if (
            current_time - timestamp
            > MESSAGE_EXPIRY_SECONDS
        ):

            expired.append(mid)

    for mid in expired:

        del processed_messages[mid]


# =====================================
# VERIFY WEBHOOK
# =====================================
@router.get("/webhook")
async def verify_webhook(
    hub_mode: str = Query(
        None,
        alias="hub.mode"
    ),
    hub_verify_token: str = Query(
        None,
        alias="hub.verify_token"
    ),
    hub_challenge: str = Query(
        None,
        alias="hub.challenge"
    )
):

    print(
        "\n🔥 WEBHOOK VERIFY HIT"
    )

    if (
        hub_mode == "subscribe"
        and hub_verify_token
        == config
        .INSTAGRAM_VERIFY_TOKEN
    ):

        print(
            "✅ WEBHOOK VERIFIED"
        )

        return PlainTextResponse(
            content=hub_challenge,
            status_code=200
        )

    print(
        "❌ TOKEN MISMATCH"
    )

    return PlainTextResponse(
        content="Verification failed",
        status_code=403
    )


# =====================================
# RECEIVE INSTAGRAM WEBHOOK
# =====================================
@router.post("/webhook")
async def receive_webhook(
    request: Request
):

    print(
        "\n🚨 INSTAGRAM WEBHOOK HIT"
    )

    try:

        body = await request.json()

        print(
            "FULL BODY:"
        )

        print(body)

        cleanup_old_messages()

        entries = body.get(
            "entry",
            []
        )

        if not entries:

            print(
                "❌ No entry found"
            )

            return {
                "status":
                "no_entry"
            }

        for entry in entries:

            messaging_events = (
                entry.get(
                    "messaging",
                    []
                )
            )

            if not messaging_events:

                continue

            for event in (
                messaging_events
            ):

                print(
                    "\nEVENT:"
                )

                print(event)

                # =====================================
                # IGNORE READ EVENTS
                # =====================================
                if (
                    "read"
                    in event
                ):

                    print(
                        "👀 Read ignored"
                    )

                    continue

                message = (
                    event.get(
                        "message",
                        {}
                    )
                )

                # =====================================
                # IGNORE ECHO
                # =====================================
                if (
                    message.get(
                        "is_echo"
                    )
                ):

                    print(
                        "🔁 Echo ignored"
                    )

                    continue

                # =====================================
                # GET MESSAGE ID
                # =====================================
                message_id = (
                    message.get(
                        "mid"
                    )
                )

                if (
                    not message_id
                ):

                    print(
                        "⚠️ No message ID"
                    )

                    continue

                # =====================================
                # DEDUPLICATION
                # =====================================
                if (
                    message_id
                    in processed_messages
                ):

                    print(
                        "🚫 Duplicate message ignored"
                    )

                    continue

                processed_messages[
                    message_id
                ] = time.time()

                print(
                    "✅ New message:",
                    message_id
                )

                # =====================================
                # USER ID
                # =====================================
                sender_id = (
                    event
                    .get(
                        "sender",
                        {}
                    )
                    .get("id")
                )

                if (
                    sender_id
                    == config
                    .INSTAGRAM_BUSINESS_ACCOUNT_ID
                ):

                    print(
                        "🤖 Self message ignored"
                    )

                    continue

                # =====================================
                # TEXT
                # =====================================
                message_text = (
                    message.get(
                        "text"
                    )
                )

                print(
                    "👤 USER:",
                    sender_id
                )

                print(
                    "💬 MESSAGE:",
                    message_text
                )

                if (
                    not sender_id
                    or not message_text
                ):

                    continue

                # =====================================
                # HUMAN TYPING DELAY
                # =====================================
                typing_delay = random.randint(
                    2,
                    5
                )

                print(
                    f"⌛ Typing for "
                    f"{typing_delay}s..."
                )

                await asyncio.sleep(
                    typing_delay
                )

                # =====================================
                # AI REPLY
                # =====================================
                print(
                    "🤖 Generating reply..."
                )

                reply = (
                    ai_agent
                    .generate_reply(
                        message_text
                    )
                )

                print(
                    "🤖 AI REPLY:"
                )

                print(reply)

                # =====================================
                # SEND MESSAGE
                # =====================================
                result = (
                    instagram_api
                    .send_message(
                        sender_id,
                        reply
                    )
                )

                print(
                    "📨 RESULT:"
                )

                print(result)

    except Exception as e:

        print(
            "\n❌ WEBHOOK ERROR"
        )

        print(str(e))

    return {
        "status":
        "processed"
    }