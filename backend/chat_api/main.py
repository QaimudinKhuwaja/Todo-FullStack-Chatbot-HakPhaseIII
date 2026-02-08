from fastapi import FastAPI
from app.api.endpoints import chat
from app.core.logging_config import setup_logging
from app.core.tracing_config import setup_tracing
from app.core.error_monitoring import setup_error_monitoring

# Setup structured logging for this service
logger = setup_logging(__name__)

# Setup distributed tracing
setup_tracing(app, "chat-api")

# Setup error monitoring
setup_error_monitoring("chat-api")

app = FastAPI()

app.include_router(chat.router, prefix="/api/v1/chat", tags=["chat"])

@app.get("/")
def read_root():
    logger.info("Root endpoint accessed.")
    return {"message": "Chat API Layer is running!"}
