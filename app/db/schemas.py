from pydantic import BaseModel
from datetime import datetime

class PostCreate(BaseModel):
    image_url: str
    caption: str
    scheduled_time: datetime

class ChatMessageCreate(BaseModel):
    user_id: str
    message: str
    role: str


class ChatMessageResponse(BaseModel):
    id: int
    user_id: str
    message: str
    role: str
    created_at: datetime

    class Config:
        from_attributes = True