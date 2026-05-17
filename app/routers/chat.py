# app/routers/chat.py
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel as PydanticBaseModel
from app.services.model_router import get_model

router = APIRouter()

# --- Request/Response shapes ---
class ChatRequest(PydanticBaseModel):
    message: str
    task: str = "chat"          # optional — defaults to "chat"
    history: list[dict] = []    # optional — previous messages for context

class ChatResponse(PydanticBaseModel):
    reply: str
    model_used: str

# --- Endpoint ---
@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    """
    Accepts a user message and returns the AI's reply.
    
    Request body:
        {
            "message": "Hello!",
            "task": "chat",         ← optional, defaults to "chat"
            "history": []           ← optional, for multi-turn conversation
        }
    """
    try:
        # Build the messages list (history + new message)
        messages = request.history + [
            {"role": "user", "content": request.message}
        ]

        # Get the right model for the task
        model = get_model(task=request.task)

        # Call the model
        reply = model.chat(messages=messages, task=request.task)

        return ChatResponse(reply=reply, model_used=model.get_model_name())

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))