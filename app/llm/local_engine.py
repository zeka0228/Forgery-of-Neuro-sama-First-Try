"""Ollama 기반 로컬 LLM 엔진."""

from __future__ import annotations

import ollama
from config.settings import settings
from .base import BaseLLMEngine
from .prompts import SYSTEM_PROMPT


class LocalEngine(BaseLLMEngine):
    """Ollama를 사용하는 로컬 LLM 엔진."""

    def __init__(self, model: str | None = None) -> None:
        super().__init__()
        self.model = model or settings.ollama_model
        self.client = ollama.Client(host=settings.ollama_host)

    def chat(self, user_message: str, system_prompt: str | None = None) -> str:
        self.history.append({"role": "user", "content": user_message})

        response = self.client.chat(
            model=self.model,
            messages=[
                {"role": "system", "content": system_prompt or SYSTEM_PROMPT},
                *self.history,
            ],
        )

        assistant_message = response["message"]["content"]
        self.history.append({"role": "assistant", "content": assistant_message})
        return assistant_message
