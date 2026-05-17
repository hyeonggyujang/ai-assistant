# app/services/model_router.py
from app.config import TASK_MODEL_MAP, DEFAULT_TASK
from app.models.claude import ClaudeModel
from app.models.openai_model import OpenAIModel
from app.models.ollama_model import OllamaModel
from app.models.base import BaseModel

def get_model(task: str = DEFAULT_TASK) -> BaseModel:
    """
    Given a task name, returns the appropriate model instance.
    
    Example:
        get_model("chat")      → ClaudeModel(claude-haiku-4-5)
        get_model("reasoning") → ClaudeModel(claude-sonnet-4-5)
        get_model("code")      → OpenAIModel(gpt-4o-mini)
        get_model("offline")   → OllamaModel(llama3)
    """
    # Fall back to default task if the requested task isn't mapped
    config = TASK_MODEL_MAP.get(task, TASK_MODEL_MAP[DEFAULT_TASK])

    provider = config["provider"]
    model_id = config["model_id"]

    if provider == "claude":
        return ClaudeModel(model_id=model_id)
    elif provider == "openai":
        return OpenAIModel(model_id=model_id)
    elif provider == "ollama":
        return OllamaModel(model_id=model_id)
    else:
        raise ValueError(f"Unknown provider: {provider}")