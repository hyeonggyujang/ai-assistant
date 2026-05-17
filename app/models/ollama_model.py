# app/models/ollama_model.py
import requests
from app.models.base import BaseModel

class OllamaModel(BaseModel):
    def __init__(self, model_id: str = "llama3.2"):
        self.model_id = model_id
        self.base_url = "http://localhost:11434/api/chat"

    def chat(self, messages: list[dict], task: str = "chat") -> str:
        response = requests.post(
            self.base_url,
            json={
                "model": self.model_id,
                "messages": messages,
                "stream": False
            }
        )
        response.raise_for_status()
        return response.json()["message"]["content"]

    def get_model_name(self) -> str:
        return self.model_id