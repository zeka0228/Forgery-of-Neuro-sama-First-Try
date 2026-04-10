"""API 기반 LLM 엔진 (Anthropic Claude)."""

from __future__ import annotations

import logging

from config.settings import settings
from .base import BaseLLMEngine
from .prompts import SYSTEM_PROMPT

logger = logging.getLogger(__name__)


class APIEngine(BaseLLMEngine):
    """Anthropic API를 사용하는 폴백 엔진."""

    def __init__(self, model: str = "claude-sonnet-4-20250514") -> None:
        super().__init__()
        self.model = model
        self._client = None

    @property
    def client(self):
        if self._client is None:
            try:
                import anthropic
                self._client = anthropic.Anthropic(api_key=settings.anthropic_api_key)
            except ImportError:
                raise RuntimeError(
                    "anthropic 패키지가 설치되지 않았습니다: pip install anthropic"
                )
        return self._client

    def chat(self, user_message: str, system_prompt: str | None = None) -> str:
        self.history.append({"role": "user", "content": user_message})

        response = self.client.messages.create(
            model=self.model,
            max_tokens=2048,
            system=system_prompt or SYSTEM_PROMPT,
            messages=self.history,
        )

        assistant_message = response.content[0].text
        self.history.append({"role": "assistant", "content": assistant_message})
        return assistant_message
