"""Configuration centrale de l'application."""

OLLAMA_BASE_URL = "http://localhost:11434"
DEFAULT_MODEL = "qwen3.5:2b"
DEFAULT_TEMPERATURE = 0.7
REQUEST_TIMEOUT = 120  # secondes

DEFAULT_SYSTEM_PROMPT = (
    "Tu es un assistant conversationnel intelligent, clair et poli. "
    "Tu réponds en français sauf si l'utilisateur utilise une autre langue. "
    "Tu donnes des réponses précises et structurées."
)

APP_TITLE = "Assistant IA local (Ollama)"
