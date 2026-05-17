# app/main.py
from fastapi import FastAPI
from app.routers import chat

app = FastAPI(
    title="AI Assistant",
    description="A customizable AI assistant with plug-and-play model routing.",
    version="0.1.0"
)

# Register routers
app.include_router(chat.router, prefix="/api/v1", tags=["chat"])

@app.get("/health")
def health_check():
    """Quick check to confirm the server is running."""
    return {"status": "ok"}