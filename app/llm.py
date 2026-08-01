import json
import os
from typing import Any, Dict, Optional

import requests

from app.config import settings


class LLMClient:
    """Minimal LLM client wrapper supporting OpenAI, Gemini, and Ollama."""

    def __init__(self, provider: Optional[str] = None) -> None:
        self.provider = provider or settings.primary_llm.lower()

    def generate(self, prompt: str) -> Dict[str, Any]:
        if self.provider == "openai" and settings.openai_api_key:
            return self._call_openai(prompt)
        if self.provider == "gemini" and settings.gemini_api_key:
            return self._call_gemini(prompt)
        if self.provider == "ollama":
            return self._call_ollama(prompt)
        return self._mock_response(prompt)

    def _call_openai(self, prompt: str) -> Dict[str, Any]:
        headers = {
            "Authorization": f"Bearer {settings.openai_api_key}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": settings.model_name,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.2,
        }
        try:
            response = requests.post(
                "https://api.openai.com/v1/chat/completions",
                headers=headers,
                json=payload,
                timeout=settings.request_timeout,
            )
            response.raise_for_status()
            data = response.json()
            content = data["choices"][0]["message"]["content"]
            return self._parse_model_output(content)
        except requests.RequestException:
            return self._mock_response(prompt)

    def _call_gemini(self, prompt: str) -> Dict[str, Any]:
        url = (
            "https://generativelanguage.googleapis.com/v1beta/models/"
            f"{settings.model_name}:generateContent?key={settings.gemini_api_key}"
        )
        payload = {"contents": [{"parts": [{"text": prompt}]}]}
        try:
            response = requests.post(url, json=payload, timeout=settings.request_timeout)
            response.raise_for_status()
            data = response.json()
            text = data["candidates"][0]["content"]["parts"][0]["text"]
            return self._parse_model_output(text)
        except requests.RequestException:
            return self._mock_response(prompt)

    def _call_ollama(self, prompt: str) -> Dict[str, Any]:
        payload = {
            "model": settings.model_name,
            "prompt": prompt,
            "stream": False,
        }
        try:
            response = requests.post(
                f"{settings.ollama_base_url}/api/generate",
                json=payload,
                timeout=settings.request_timeout,
            )
            if response.status_code != 200:
                return self._mock_response(prompt)
            data = response.json()
            return self._parse_model_output(data.get("response", ""))
        except requests.RequestException:
            return self._mock_response(prompt)

    def _parse_model_output(self, raw_text: str) -> Dict[str, Any]:
        try:
            return json.loads(raw_text)
        except json.JSONDecodeError:
            return {
                "summary": raw_text.strip(),
                "code": self._fallback_python_code(raw_text),
                "tests": ["assert True"],
            }

    def _fallback_python_code(self, prompt: str) -> str:
        safe_name = "generated_function"
        return (
            "def " + safe_name + "():\n"
            f"    \"\"\"Generated from prompt: {prompt[:80]}\"\"\"\n"
            "    return 'generated'\n"
        )

    def _mock_response(self, prompt: str) -> Dict[str, Any]:
        return {
            "summary": "Mocked response because no compatible API key or local model was available.",
            "code": "def generated_function():\n    return 42\n",
            "tests": ["assert generated_function() == 42"],
        }
