from typing import Optional
from sqlmodel import Field, Relationship, SQLModel
import datetime
from .conversation import Conversation # Import Conversation from the new file

class Message(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    conversation_id: Optional[int] = Field(default=None, foreign_key="conversation.id")
    role: str
    content: str
    timestamp: datetime.datetime = Field(default_factory=datetime.datetime.utcnow)

    conversation: Optional[Conversation] = Relationship(back_populates="messages")
