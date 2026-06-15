from __future__ import annotations

import httpx

from edith.core.config import Settings


class OllamaClient:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def chat(self, messages: list[dict[str, str]]) -> str:
        try:
            return self._chat_with_model(self.settings.primary_model, messages)
        except httpx.HTTPError:
            return self._chat_with_model(self.settings.fallback_model, messages)

    def _chat_with_model(self, model: str, messages: list[dict[str, str]]) -> str:
        response = httpx.post(
            f"{self.settings.ollama_base_url}/api/chat",
            json={
                "model": model,
                "messages": messages,
                "stream": False,
                "options": {
                    "num_predict": self.settings.model_num_predict,
                    "temperature": 0.4,
                },
            },
            timeout=self.settings.model_timeout_seconds,
        )
        response.raise_for_status()
        payload = response.json()
        return payload.get("message", {}).get("content", "").strip()
