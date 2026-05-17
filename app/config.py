# app/config.py
import os
from dotenv import load_dotenv

load_dotenv()  # loads variables from .env file into os.environ

# --- API Keys ---
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")

# --- Task → Model Mapping ---
# This is the plug-and-play control panel.
# Change the value here to swap which model handles a task.
TASK_MODEL_MAP = {
    "chat":      {"provider": "ollama", "model_id": "llama3.2"},
    "reasoning": {"provider": "ollama", "model_id": "llama3.2"},
    "code":      {"provider": "ollama", "model_id": "llama3.2"},
    "offline":   {"provider": "ollama", "model_id": "llama3.2"},
}

# --- Default task if none is specified ---
DEFAULT_TASK = "chat"