# app/models/claude.py
import anthropic
from app.models.base import BaseModel

class ClaudeModel(BaseModel):
    """
    Claude implementation using Anthropic's API.
    Default model: claude-haiku (cheapest, fast, good for chat).
    Can be overridden via config for heavier tasks.
    """

    def __init__(self, model_id: str = "claude-haiku-4-5"):
        """
        Args:
            model_id: The specific Claude model to use.
                      Defaults to Haiku for cost efficiency.
        """
        self.model_id = model_id
        self.client = anthropic.Anthropic()  # picks up ANTHROPIC_API_KEY from env

    def chat(self, messages: list[dict], task: str = "chat") -> str:
        response = self.client.messages.create(
            model=self.model_id,
            max_tokens=1024,
            messages=messages
        )
        return response.content[0].text

    def get_model_name(self) -> str:
        return self.model_id