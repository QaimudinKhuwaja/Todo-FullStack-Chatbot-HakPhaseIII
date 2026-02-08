from tenacity import retry, stop_after_attempt, wait_fixed, circuit_breaker, wait_exponential, stop_after_delay
import httpx
import logging

logger = logging.getLogger(__name__)

# Define a custom exception for circuit breaking
class CircuitBreakerOpen(Exception):
    pass

# Circuit breaker settings
# Fail 3 requests within 5 seconds to open the circuit
# Reopen after 10 seconds
circuit_breaker_policy = retry(
    reraise=True,
    stop=stop_after_attempt(3) | stop_after_delay(5),
    wait=wait_exponential(multiplier=1, min=1, max=10),
    retry_error_callback=lambda retry_state: CircuitBreakerOpen(
        f"Circuit breaker is open for {retry_state.fn.__name__}"
    )
)

@circuit_breaker_policy
async def call_external_api_with_circuit_breaker(url: str, method: str, **kwargs):
    """
    Stub for calling an external API with a circuit breaker.
    """
    async with httpx.AsyncClient() as client:
        try:
            response = await client.request(method, url, **kwargs)
            response.raise_for_status()
            return response
        except httpx.RequestError as e:
            logger.error(f"Request failed: {e}")
            raise
        except httpx.HTTPStatusError as e:
            logger.error(f"HTTP error: {e.response.status_code}")
            raise
