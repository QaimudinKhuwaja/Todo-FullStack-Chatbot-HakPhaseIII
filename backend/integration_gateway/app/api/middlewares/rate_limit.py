from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse
from starlette import status
import time

# In a real implementation, this would use a proper distributed cache like Redis
_REQUEST_COUNTS = {}
_RATE_LIMIT = 5  # requests per second
_WINDOW_SIZE = 1 # second

class RateLimitMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        client_ip = request.client.host if request.client else "unknown"
        current_time = time.time()

        # Clean up old requests outside the window
        _REQUEST_COUNTS[client_ip] = [
            t for t in _REQUEST_COUNTS.get(client_ip, []) if t > current_time - _WINDOW_SIZE
        ]

        if len(_REQUEST_COUNTS.get(client_ip, [])) >= _RATE_LIMIT:
            return JSONResponse(
                {"detail": "Rate limit exceeded"},
                status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            )
        
        _REQUEST_COUNTS.setdefault(client_ip, []).append(current_time)

        response = await call_next(request)
        return response
