# app/models/base.py
from abc import ABC, abstractmethod

class BaseModel(ABC):
    """
    Abstract base class for all LLM model implementations.
    Every model (Claude, OpenAI, Ollama) must implement these methods.
    This is what makes the plug-and-play pattern work.
    """

    @abstractmethod
    def chat(self, messages: list[dict], task: str = "chat") -> str:
        """
        Send a list of messages to the model and return its response.

        Args:
            messages: Conversation history in the format:
                      [{"role": "user", "content": "Hello"}]
            task:     The task type (e.g. "chat", "reasoning", "code")
                      Models can use this to adjust their behavior.

        Returns:
            The model's response as a plain string.
        """
        pass

    @abstractmethod
    def get_model_name(self) -> str:
        """
        Returns the model's identifier string.
        Useful for logging which model handled a request.
        """
        pass