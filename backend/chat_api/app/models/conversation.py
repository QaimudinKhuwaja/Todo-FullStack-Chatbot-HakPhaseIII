from typing import List, Optional
from sqlmodel import Field, Relationship, SQLModel
import datetime
from .message import Message # Import Message from the new file

class Conversation(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str
    start_time: datetime.datetime = Field(default_factory=datetime.datetime.utcnow)
    end_time: Optional[datetime.datetime] = None

    messages: List[Message] = Relationship(back_populates="conversation")
