from fastapi import FastAPI
from app.api.endpoints import ai
from app.core.logging_config import setup_logging
from app.core.tracing_config import setup_tracing
from app.core.error_monitoring import setup_error_monitoring
from app.api.middlewares.rate_limit import RateLimitMiddleware # Import RateLimitMiddleware

# Setup structured logging for this service
logger = setup_logging(__name__)

# Setup distributed tracing
setup_tracing(app, "ai-service")

# Setup error monitoring
setup_error_monitoring("ai-service")

app = FastAPI()

app.add_middleware(RateLimitMiddleware) # Add RateLimitMiddleware

app.include_router(ai.router, prefix="/api/v1/ai", tags=["ai"])

@app.get("/")
def read_root():
    logger.info("Root endpoint accessed.")
    return {"message": "AI Service Layer is running!"}
