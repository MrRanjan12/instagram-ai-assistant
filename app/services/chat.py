from typing import List
from app.db.database import SessionLocal
from app.db.models import ChatMessage


# ======================================
# SAVE MESSAGE
# ======================================
def save_message(
    user_id: str,
    message: str,
    role: str
):
    db = SessionLocal()

    try:
        msg = ChatMessage(
            user_id=user_id,
            message=message,
            role=role
        )

        db.add(msg)
        db.commit()
        db.refresh(msg)

        return msg

    except Exception as e:
        db.rollback()
        print(f"DB ERROR (save): {e}")
        return None

    finally:
        db.close()


# ======================================
# BACKWARD COMPATIBILITY
# webhook.py expects add_message()
# ======================================
def add_message(
    user_id: str,
    message: str,
    role: str
):
    """
    Alias for save_message()
    Keeps older imports working.
    """
    return save_message(
        user_id=user_id,
        message=message,
        role=role
    )


# ======================================
# GET LAST MESSAGES
# ======================================
def get_last_messages(
    user_id: str,
    limit: int = 5
) -> List[ChatMessage]:

    db = SessionLocal()

    try:
        messages = (
            db.query(ChatMessage)
            .filter(
                ChatMessage.user_id == user_id
            )
            .order_by(
                ChatMessage.created_at.desc()
            )
            .limit(limit)
            .all()
        )

        # oldest → newest
        return list(reversed(messages))

    except Exception as e:
        print(f"DB ERROR (fetch): {e}")
        return []

    finally:
        db.close()