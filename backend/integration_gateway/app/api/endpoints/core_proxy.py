from fastapi import APIRouter, Request, Response, Depends, HTTPException, status
import httpx
from ..core.auth import get_current_user_stub
from ..core.circuit_breaker import call_external_api_with_circuit_breaker, CircuitBreakerOpen # Import circuit breaker

router = APIRouter()

EXISTING_BACKEND_URL = "http://localhost:8000" 

@router.api_route("/{path:path}", methods=["GET", "POST", "PUT", "DELETE"])
async def proxy_core_apis(
    path: str, 
    request: Request,
    current_user: dict = Depends(get_current_user_stub)
):
    """
    Stub for proxying requests to existing backend APIs.
    """
    url = f"{EXISTING_BACKEND_URL}/{path}"
    
    # Prepare headers to forward user context
    headers_to_forward = {key: value for key, value in request.headers.items()}
    headers_to_forward["X-User-ID"] = current_user.get("user_id", "anonymous")

    try:
        response = await call_external_api_with_circuit_breaker(
            url=url,
            method=request.method,
            headers=headers_to_forward,
            params=request.query_params,
            content=await request.body()
        )
        return Response(content=response.content, status_code=response.status_code, headers=response.headers)
    except CircuitBreakerOpen:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Service temporarily unavailable due to circuit breaker"
        )
    except Exception as e:
        # Catch other potential exceptions during the API call
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"An error occurred while proxying the request: {e}"
        )