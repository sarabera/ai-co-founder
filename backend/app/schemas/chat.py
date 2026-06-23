from pydantic import BaseModel, Field
from datetime import datetime
from uuid import UUID
from typing import Optional, List, Dict, Any


class ChatMessage(BaseModel):
    message: str = Field(..., min_length=1)


class ChatResponse(BaseModel):
    response: str
    agents_involved: List[str] = []
    context: Dict[str, Any] = {}


class ConversationInDB(BaseModel):
    id: UUID
    startup_id: UUID
    user_message: str
    ai_response: str
    agents_involved: List[str]
    context: Dict[str, Any]
    created_at: datetime

    class Config:
        from_attributes = True


class Conversation(ConversationInDB):
    pass
