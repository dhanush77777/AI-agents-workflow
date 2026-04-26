from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    # OpenAI-compatible (Groq / Ollama / Together AI / OpenRouter / real OpenAI)
    openai_compatible_api_key: str = ""
    openai_compatible_base_url: str = ""   # empty = real OpenAI API

    # Telegram
    telegram_bot_token: str = ""

    # Platform
    database_url: str = "sqlite+aiosqlite:///./platform.db"
    cors_origins: List[str] = ["http://localhost:5173", "http://localhost:3000"]
    default_model: str = "llama-3.3-70b-versatile"

    model_config = {"env_file": ".env", "extra": "ignore"}


settings = Settings()

AVAILABLE_MODELS = [
    # ── Groq (free tier, fast) ────────────────────────────────────────────────
    {"id": "llama-3.3-70b-versatile", "name": "Llama 3.3 70B (Groq)",   "provider": "groq"},
    {"id": "llama-3.1-8b-instant",    "name": "Llama 3.1 8B (Groq)",    "provider": "groq"},
    {"id": "llama3-70b-8192",         "name": "Llama 3 70B (Groq)",     "provider": "groq"},
    {"id": "mixtral-8x7b-32768",      "name": "Mixtral 8x7B (Groq)",    "provider": "groq"},
    {"id": "gemma2-9b-it",            "name": "Gemma 2 9B (Groq)",      "provider": "groq"},
    # ── Ollama (local) ────────────────────────────────────────────────────────
    {"id": "ollama/llama3.2",         "name": "Llama 3.2 (Ollama)",     "provider": "ollama"},
    {"id": "ollama/mistral",          "name": "Mistral (Ollama)",       "provider": "ollama"},
    {"id": "ollama/qwen2.5",          "name": "Qwen 2.5 (Ollama)",      "provider": "ollama"},
    {"id": "ollama/phi4",             "name": "Phi-4 (Ollama)",         "provider": "ollama"},
    # ── Together AI ───────────────────────────────────────────────────────────
    {"id": "meta-llama/Llama-3.3-70B-Instruct-Turbo", "name": "Llama 3.3 70B (Together)", "provider": "together"},
    {"id": "mistralai/Mixtral-8x7B-Instruct-v0.1",    "name": "Mixtral 8x7B (Together)",  "provider": "together"},
]

AVAILABLE_TOOLS = [
    {"id": "web_search",    "name": "Web Search",    "description": "Search the internet using DuckDuckGo"},
    {"id": "calculator",    "name": "Calculator",    "description": "Perform mathematical calculations"},
    {"id": "http_request",  "name": "HTTP Request",  "description": "Make HTTP GET requests to external APIs"},
    {"id": "datetime_tool", "name": "Date & Time",   "description": "Get the current date and time"},
    {"id": "text_analysis", "name": "Text Analysis", "description": "Analyze and extract information from text"},
]
