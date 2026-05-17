import logging
from typing import List, Dict, Any, Optional
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from datetime import datetime

from app.db.database import get_db
from app.db.models import ChatMessage
from app.db.schemas import ChatMessageCreate
from app.services.ai import generate_smart_reply, generate_reply, ai_agent

# Setup production logging
logger = logging.getLogger(__name__)

# Prefix "/chat" is already defined in main.py
router = APIRouter(tags=["Chat"])


# ======================================
# HEALTH CHECK
# ======================================
@router.get("/health")
def health_check():
    """
    Check if chat service is running
    """
    return {
        "status": "healthy",
        "service": "chat",
        "timestamp": datetime.now().isoformat()
    }


# ======================================
# SEED DATA (Development Only)
# ======================================
@router.post("/seed", status_code=status.HTTP_201_CREATED)
def seed_data(db: Session = Depends(get_db)):
    """
    Seeds initial chat data for testing purposes.
    """
    logger.info("🔥 Seeding chat data...")
    
    sample_messages = [
        ChatMessage(user_id="user_1", message="Hello bro", role="user"),
        ChatMessage(user_id="user_1", message="Hi! How can I help?", role="assistant"),
        ChatMessage(user_id="user_2", message="What do you do?", role="user"),
        ChatMessage(user_id="user_2", message="I automate Instagram DMs 🚀", role="assistant"),
        ChatMessage(user_id="user_3", message="How much does it cost?", role="user"),
        ChatMessage(user_id="user_3", message="Thanks for asking! Could you please specify which service you're interested in?", role="assistant")
    ]
    
    try:
        # Check if data already exists
        existing = db.query(ChatMessage).first()
        if existing:
            return {"status": "skipped", "message": "Data already exists"}
        
        db.add_all(sample_messages)
        db.commit()
        return {"status": "success", "message": "Chat data seeded", "count": len(sample_messages)}
    except Exception as e:
        db.rollback()
        logger.error(f"Seeding failed: {e}")
        raise HTTPException(status_code=500, detail=f"Seeding failed: {str(e)}")


# ======================================
# CLEAR CHAT HISTORY
# ======================================
@router.delete("/clear/{user_id}")
def clear_chat_history(user_id: str, db: Session = Depends(get_db)):
    """
    Clear chat history for a specific user
    """
    try:
        deleted_count = db.query(ChatMessage).filter(
            ChatMessage.user_id == user_id
        ).delete()
        
        db.commit()
        
        return {
            "status": "success",
            "message": f"Deleted {deleted_count} messages for user {user_id}"
        }
    except Exception as e:
        db.rollback()
        logger.error(f"Clear history failed: {e}")
        raise HTTPException(status_code=500, detail="Failed to clear chat history")


# ======================================
# GET ALL USERS (Chat List)
# ======================================
@router.get("/users", response_model=List[str])
def get_users(db: Session = Depends(get_db)):
    """
    Returns a distinct list of user IDs who have interacted with the assistant.
    """
    try:
        user_query = db.query(ChatMessage.user_id).distinct().all()
        users = [u[0] for u in user_query]
        logger.info(f"Retrieved {len(users)} users")
        return users
    except Exception as e:
        logger.error(f"Get users failed: {e}")
        raise HTTPException(status_code=500, detail="Failed to retrieve users")


# ======================================
# GET MESSAGES FOR A SPECIFIC USER
# ======================================
@router.get("/{user_id}", response_model=List[Dict[str, Any]])
def get_chat(
    user_id: str, 
    limit: Optional[int] = Query(50, description="Maximum number of messages to return"),
    db: Session = Depends(get_db)
):
    """
    Retrieves chat history for a specific user, ordered by time.
    """
    try:
        messages = db.query(ChatMessage).filter(
            ChatMessage.user_id == user_id
        ).order_by(ChatMessage.created_at.asc()).limit(limit).all()
        
        if not messages:
            # Return empty list instead of 404 to avoid breaking frontend
            return []
            
        return [
            {
                "id": m.id,
                "user_id": m.user_id,
                "role": m.role,
                "message": m.message,
                "created_at": m.created_at.isoformat() if m.created_at else None
            } for m in messages
        ]
    except Exception as e:
        logger.error(f"Get chat failed for user {user_id}: {e}")
        raise HTTPException(status_code=500, detail="Failed to retrieve chat history")


# ======================================
# GET RECENT MESSAGES (Last N)
# ======================================
@router.get("/{user_id}/recent")
def get_recent_messages(
    user_id: str,
    limit: int = Query(10, description="Number of recent messages to retrieve"),
    db: Session = Depends(get_db)
):
    """
    Retrieves recent messages for a specific user
    """
    try:
        messages = db.query(ChatMessage).filter(
            ChatMessage.user_id == user_id
        ).order_by(ChatMessage.created_at.desc()).limit(limit).all()
        
        # Reverse to show chronological order
        messages.reverse()
        
        return [
            {
                "role": m.role,
                "message": m.message,
                "created_at": m.created_at.isoformat() if m.created_at else None
            } for m in messages
        ]
    except Exception as e:
        logger.error(f"Get recent messages failed: {e}")
        raise HTTPException(status_code=500, detail="Failed to retrieve recent messages")


# ======================================
# SEND MESSAGE (Manual + AI Auto-Reply)
# ======================================
@router.post("/send", status_code=status.HTTP_201_CREATED)
def send_message(
    data: ChatMessageCreate, 
    use_smart_reply: bool = Query(True, description="Use smart reply with memory"),
    db: Session = Depends(get_db)
):
    """
    Saves a user message and automatically generates/saves an AI response.
    
    - If use_smart_reply=True: Uses AI with conversation memory
    - If use_smart_reply=False: Uses basic business reply
    """
    try:
        # 1. Save User Message
        user_msg = ChatMessage(
            user_id=data.user_id,
            message=data.message,
            role="user"
        )
        db.add(user_msg)
        db.flush()  # Get ID without committing
        logger.info(f"Saved user message from {data.user_id}: {data.message[:50]}...")

        # 2. Generate AI Reply with safety fallback
        reply = None
        try:
            if use_smart_reply:
                # Use smart reply with conversation memory
                reply = generate_smart_reply(data.user_id, data.message)
                logger.info(f"Generated smart reply for {data.user_id}")
            else:
                # Use basic business reply
                reply = generate_reply(data.message)
                logger.info(f"Generated basic reply for {data.user_id}")
            
            # Validate reply
            if not reply or not isinstance(reply, str):
                reply = "I'm sorry, I'm having trouble thinking right now. 🤖"
                
        except Exception as ai_err:
            logger.error(f"AI Service Error: {ai_err}")
            reply = "Assistant is temporarily unavailable. Please try again later."

        # 3. Save AI Reply
        bot_msg = ChatMessage(
            user_id=data.user_id,
            message=reply,
            role="assistant"
        )
        db.add(bot_msg)
        db.commit()

        logger.info(f"Successfully processed message for {data.user_id}")

        return {
            "status": "success",
            "user_message": {
                "text": data.message,
                "id": user_msg.id
            },
            "bot_reply": {
                "text": reply,
                "id": bot_msg.id
            },
            "timestamp": datetime.now().isoformat()
        }

    except Exception as e:
        db.rollback()
        logger.error(f"Chat error: {str(e)}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Message could not be processed: {str(e)}"
        )


# ======================================
# SEND BULK MESSAGES (For testing)
# ======================================
@router.post("/bulk-send")
def send_bulk_messages(
    messages: List[ChatMessageCreate],
    db: Session = Depends(get_db)
):
    """
    Send multiple messages in bulk (useful for testing)
    """
    results = []
    
    for msg in messages:
        try:
            # Save user message
            user_msg = ChatMessage(
                user_id=msg.user_id,
                message=msg.message,
                role="user"
            )
            db.add(user_msg)
            db.flush()
            
            # Generate reply
            try:
                reply = generate_smart_reply(msg.user_id, msg.message)
                if not reply:
                    reply = "I'm here to help! 🤖"
            except:
                reply = "Service temporarily unavailable. Please try again."
            
            # Save bot reply
            bot_msg = ChatMessage(
                user_id=msg.user_id,
                message=reply,
                role="assistant"
            )
            db.add(bot_msg)
            
            results.append({
                "user_id": msg.user_id,
                "user_message": msg.message,
                "bot_reply": reply,
                "status": "success"
            })
            
        except Exception as e:
            results.append({
                "user_id": msg.user_id,
                "user_message": msg.message,
                "error": str(e),
                "status": "failed"
            })
    
    db.commit()
    
    return {
        "total": len(messages),
        "results": results
    }


# ======================================
# DELETE MESSAGE BY ID
# ======================================
@router.delete("/message/{message_id}")
def delete_message(
    message_id: int,
    db: Session = Depends(get_db)
):
    """
    Delete a specific message by ID
    """
    try:
        message = db.query(ChatMessage).filter(ChatMessage.id == message_id).first()
        
        if not message:
            raise HTTPException(status_code=404, detail="Message not found")
        
        db.delete(message)
        db.commit()
        
        return {
            "status": "success",
            "message": f"Deleted message {message_id}"
        }
    except HTTPException:
        raise
    except Exception as e:
        db.rollback()
        logger.error(f"Delete message failed: {e}")
        raise HTTPException(status_code=500, detail="Failed to delete message")


# ======================================
# GET CONVERSATION STATS
# ======================================
@router.get("/stats/{user_id}")
def get_conversation_stats(user_id: str, db: Session = Depends(get_db)):
    """
    Get statistics about a user's conversation
    """
    try:
        # Get all messages for user
        messages = db.query(ChatMessage).filter(ChatMessage.user_id == user_id).all()
        
        user_messages = [m for m in messages if m.role == "user"]
        bot_messages = [m for m in messages if m.role == "assistant"]
        
        return {
            "user_id": user_id,
            "total_messages": len(messages),
            "user_messages": len(user_messages),
            "bot_messages": len(bot_messages),
            "first_message": user_messages[0].created_at.isoformat() if user_messages else None,
            "last_message": messages[-1].created_at.isoformat() if messages else None
        }
    except Exception as e:
        logger.error(f"Get stats failed: {e}")
        raise HTTPException(status_code=500, detail="Failed to retrieve stats")
    
