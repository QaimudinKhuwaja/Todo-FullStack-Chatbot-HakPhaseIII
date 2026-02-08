from fastapi import APIRouter
from pydantic import BaseModel
from typing import List

router = APIRouter()

class ChatMessage(BaseModel):
    role: str
    content: str

class ChatResponse(BaseModel):
    message: str

@router.post("/chat")
async def chat(messages: List[ChatMessage]):
    """
    Stub for handling chat messages.
    """
    return ChatResponse(message=f"Chat response for: {messages[-1].content}")

@router.get("/history/{conversation_id}")
async def get_history(conversation_id: str):
    """
    Stub for retrieving chat history.
    """
    return {"conversation_id": conversation_id, "messages": []}