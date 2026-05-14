from fastapi import FastAPI

from app.routes.webhook import router
from app.middleware.error_handler import global_exception_handler

app = FastAPI(
    title="Nistula AI Messaging Platform",
    description="""
AI-powered unified guest communication system
for multi-channel hospitality operations.

Features:
- Unified message ingestion
- AI-generated guest replies
- Deterministic confidence scoring
- Intelligent escalation routing
- Multi-channel normalization
""",
    version="1.0.0"
)

app.include_router(router)

app.add_exception_handler(
    Exception,
    global_exception_handler
)


@app.get("/")
async def root():

    return {
        "message": "Nistula AI Messaging Platform Running"
    }