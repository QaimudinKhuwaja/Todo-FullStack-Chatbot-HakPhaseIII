from tenacity import retry, stop_after_attempt, wait_exponential
import random
import asyncio

@retry(
    stop=stop_after_attempt(5),
    wait=wait_exponential(multiplier=1, min=1, max=10),
    reraise=True # Re-raise the last exception if all retries fail
)
async def generate_llm_response_stub(prompt: str):
    """
    Stub for generating response from LLM with retry logic.
    """
    # Simulate an occasional failure for testing retry
    if random.random() < 0.5: # 50% chance of failure
        print(f"Simulating failure for generate_llm_response_stub with prompt: {prompt}")
        raise Exception("Simulated LLM API failure")
    return f"LLM response for: {prompt}"

@retry(
    stop=stop_after_attempt(5),
    wait=wait_exponential(multiplier=1, min=1, max=10),
    reraise=True # Re-raise the last exception if all retries fail
)
async def process_llm_input_stub(input_data: dict):
    """
    Stub for processing input for LLM with retry logic.
    """
    # Simulate an occasional failure for testing retry
    if random.random() < 0.5: # 50% chance of failure
        print(f"Simulating failure for process_llm_input_stub with input: {input_data}")
        raise Exception("Simulated LLM API failure")
    return {"processed_input": input_data}