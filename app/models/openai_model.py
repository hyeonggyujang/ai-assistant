# app/models/openai_model.py
from app.models.base import BaseModel

class OpenAIModel(BaseModel):
    """
    OpenAI implementation (stubbed — not yet active).
    Follows the same interface as ClaudeModel so it can be
    swapped in via the model router without changing any other code.
    """

    def __init__(self, model_id: str = "gpt-4o-mini"):
        self.model_id = model_id

    def chat(self, messages: list[dict], task: str = "chat") -> str:
        # TODO: implement in a future milestone
        return f"[OpenAI stub] Would send {len(messages)} messages to {self.model_id}"

    def get_model_name(self) -> str:
        return self.model_id