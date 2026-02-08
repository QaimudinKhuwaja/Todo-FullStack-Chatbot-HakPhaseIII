async def start_conversation_stub(user_id: str):
    """
    Stub for starting a new conversation.
    """
    return {"conversation_id": "new_conversation_id", "user_id": user_id}

async def get_conversation_history_stub(conversation_id: str):
    """
    Stub for retrieving conversation history.
    """
    return {"conversation_id": conversation_id, "messages": []}

async def update_session_context_stub(conversation_id: str, context: dict):
    """
    Stub for updating session context.
    """
    return {"conversation_id": conversation_id, "updated_context": context}