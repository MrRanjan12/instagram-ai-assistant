from sqlalchemy import Column, Integer, String, DateTime
from app.db.database import Base
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

class Post(Base):
    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)
    image_url = Column(String, nullable=False)
    caption = Column(String, nullable=True)
    scheduled_time = Column(DateTime, nullable=False)
    status = Column(String, default="pending")
    created_at = Column(DateTime, default=datetime.utcnow)

class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True)  # Instagram sender ID
    message = Column(String)
    role = Column(String)  # "user" or "assistant"
    created_at = Column(DateTime, default=datetime.utcnow)

