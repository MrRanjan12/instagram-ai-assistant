from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, timedelta
from typing import List, Dict, Any

from app.db.database import get_db
from app.db.models import Post

# Prefix is handled in main.py to avoid 404s
router = APIRouter(tags=["Analytics"])

@router.get("/")
def get_analytics(db: Session = Depends(get_db)) -> Dict[str, Any]:
    """
    Returns overall post statistics.
    Optimized to perform a single aggregate query instead of 4 separate counts.
    """
    # 🏎️ Performance Optimization: One query to rule them all
    stats = db.query(
        Post.status, 
        func.count(Post.id)
    ).group_by(Post.status).all()
    
    # Convert list of tuples to a dictionary
    status_counts = {status: count for status, count in stats}
    
    posted = status_counts.get("posted", 0)
    pending = status_counts.get("pending", 0)
    failed = status_counts.get("failed", 0)
    total = posted + pending + failed

    success_rate = (posted / total * 100) if total > 0 else 0

    return {
        "total_posts": total,
        "posted": posted,
        "pending": pending,
        "failed": failed,
        "success_rate": round(success_rate, 2)
    }

@router.get("/daily")
def get_daily_posts(db: Session = Depends(get_db)) -> List[Dict[str, Any]]:
    """
    Returns daily post breakdown. 
    Includes empty dates to ensure frontend charts don't break.
    """
    results = (
        db.query(
            func.date(Post.scheduled_time).label("date"),
            Post.status,
            func.count(Post.id).label("count")
        )
        .group_by(func.date(Post.scheduled_time), Post.status)
        .order_by(func.date(Post.scheduled_time))
        .all()
    )

    if not results:
        return []

    # 🔄 Build the map
    daily_map = {}
    for r in results:
        date_str = str(r.date)
        if date_str not in daily_map:
            daily_map[date_str] = {"date": date_str, "posted": 0, "failed": 0}

        if r.status in ["posted", "failed"]:
            daily_map[date_str][r.status] = r.count

    # 🧠 Date Gap Filling
    sorted_keys = sorted(daily_map.keys())
    start_date = datetime.strptime(sorted_keys[0], "%Y-%m-%d")
    end_date = datetime.strptime(sorted_keys[-1], "%Y-%m-%d")

    final_data = []
    current = start_date
    while current <= end_date:
        key = current.strftime("%Y-%m-%d")
        final_data.append(
            daily_map.get(key, {"date": key, "posted": 0, "failed": 0})
        )
        current += timedelta(days=1)

    return final_data