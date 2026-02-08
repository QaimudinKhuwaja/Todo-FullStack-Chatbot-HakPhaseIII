from fastapi import FastAPI
from app.api.endpoints import core_proxy
from app.api.middlewares.validation import ValidationMiddleware
from app.api.middlewares.rate_limit import RateLimitMiddleware # Import RateLimitMiddleware
from starlette.middleware.base import BaseHTTPMiddleware # Import BaseHTTPMiddleware as it's used in ValidationMiddleware
from app.core.logging_config import setup_logging
from app.core.tracing_config import setup_tracing
from app.core.error_monitoring import setup_error_monitoring

# Setup structured logging for this service
logger = setup_logging(__name__)

# Setup distributed tracing
setup_tracing(app, "integration-gateway")

# Setup error monitoring
setup_error_monitoring("integration-gateway")

app = FastAPI()

app.add_middleware(RateLimitMiddleware) # Add RateLimitMiddleware
app.add_middleware(ValidationMiddleware)

app.include_router(core_proxy.router, prefix="/api/v1/core", tags=["core_proxy"])

@app.get("/")
def read_root():
    logger.info("Root endpoint accessed.")
    return {"message": "Integration Gateway is running!"}
