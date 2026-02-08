from fastapi import APIRouter
from ..core.fallback_strategy import apply_fallback_strategy
import random

router = APIRouter()

@router.post("/generate_response")
async def generate_response():
    """
    Stub for generating AI response, with fallback.
    """
    try:
        # Simulate an occasional failure
        if random.random() < 0.2: # 20% chance of failure
            raise Exception("Simulated AI service failure during response generation")
        return {"message": "Generate response endpoint stub"}
    except Exception as e:
        print(f"Error in generate_response: {e}")
        return {"message": await apply_fallback_strategy("generate_response_input", "generate_response")}

@router.post("/process_input")
async def process_input():
    """
    Stub for processing user input, with fallback.
    """
    try:
        # Simulate an occasional failure
        if random.random() < 0.2: # 20% chance of failure
            raise Exception("Simulated AI service failure during input processing")
        return {"message": "Process input endpoint stub"}
    except Exception as e:
        print(f"Error in process_input: {e}")
        return {"message": await apply_fallback_strategy("process_input_data", "process_input")}