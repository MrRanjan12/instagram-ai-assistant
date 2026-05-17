import logging
from typing import List, Dict, Any
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.db.models import Post
from app.db.schemas import PostCreate
from app.services.ai import generate_caption
from app.utils.humanizer import get_human_time

# Setup logger for production debugging
logger = logging.getLogger(__name__)

# Prefix "/posts" is already defined in main.py
router = APIRouter(tags=["Posts"])

# ➕ CREATE POST
@router.post("/", response_model=Dict[str, Any], status_code=status.HTTP_201_CREATED)
def create_post(post: PostCreate, db: Session = Depends(get_db)):
    """
    Creates a new Instagram post. 
    Generates AI captions if empty and humanizes the scheduling time to prevent bot detection.
    """
    try:
        # 🧠 1. Caption Generation Logic
        final_caption = post.caption
        if not final_caption or not final_caption.strip():
            logger.info("Empty caption received. Generating AI caption...")
            # If caption is empty, use 'coding' as a default topic for the AI
            final_caption = generate_caption("software development")

        # Safety fallback if AI fails
        if not final_caption:
            final_caption = "New update coming soon! 🚀 #coding #tech"

        # 🧠 2. Apply Humanizer (Randomizes minutes/seconds to avoid 'exact hour' bot patterns)
        try:
            human_time = get_human_time(post.scheduled_time)
        except Exception as e:
            logger.error(f"Humanizer failed: {e}")
            human_time = post.scheduled_time

        # 💾 3. Save to Database
        new_post = Post(
            image_url=post.image_url,
            caption=final_caption,
            scheduled_time=human_time,
            status="pending"  # Explicitly set initial status
        )

        db.add(new_post)
        db.commit()
        db.refresh(new_post)

        return {
            "status": "success",
            "message": "Post scheduled successfully",
            "data": {
                "id": new_post.id,
                "caption": new_post.caption,
                "scheduled_time": new_post.scheduled_time,
                "status": new_post.status
            }
        }

    except Exception as e:
        db.rollback()
        logger.error(f"Failed to create post: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Could not schedule post. Please check server logs."
        )


# 📄 GET ALL POSTS
@router.get("/", response_model=List[Dict[str, Any]])
def get_posts(db: Session = Depends(get_db)):
    """
    Fetches the last 50 posts sorted by most recent first.
    """
    posts = db.query(Post).order_by(Post.id.desc()).limit(50).all()
    
    # We return a list of objects. FastAPI handles the conversion to JSON.
    return [
        {
            "id": p.id,
            "image_url": p.image_url,
            "caption": p.caption,
            "scheduled_time": p.scheduled_time,
            "status": p.status
        } for p in posts
    ]