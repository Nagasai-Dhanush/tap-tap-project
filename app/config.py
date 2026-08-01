import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    def __init__(self) -> None:
        self.openai_api_key = os.getenv("OPENAI_API_KEY", "")
        self.gemini_api_key = os.getenv("GEMINI_API_KEY", "")
        self.ollama_base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        self.primary_llm = os.getenv("PRIMARY_LLM", "gemini")
        self.secondary_llm = os.getenv("SECONDARY_LLM", "gemini")
        self.model_name = os.getenv("MODEL_NAME", "gemini-1.5-flash")
        self.model_name_fallback = os.getenv("MODEL_NAME_FALLBACK", "gemini-1.5-flash")
        self.request_timeout = int(os.getenv("REQUEST_TIMEOUT", "30"))

    @property
    def has_any_api_key(self) -> bool:
        return bool(self.openai_api_key or self.gemini_api_key)


settings = Settings()
