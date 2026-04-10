"""LLM 엔진 라우팅 — 로컬과 API 사이에서 적절한 엔진을 선택합니다."""

from __future__ import annotations

import logging

from app.core.router import TaskRouter, TaskComplexity
from .base import BaseLLMEngine
from .local_engine import LocalEngine
from .api_engine import APIEngine

logger = logging.getLogger(__name__)


class LLMRouter:
    """TaskRouter의 판단에 따라 로컬/API 엔진을 선택하여 응답합니다."""

    def __init__(self) -> None:
        self._local = LocalEngine()
        self._api: APIEngine | None = None
        self._task_router = TaskRouter()

    @property
    def api(self) -> APIEngine:
        """API 엔진을 지연 초기화합니다."""
        if self._api is None:
            self._api = APIEngine()
        return self._api

    def chat(
        self,
        user_message: str,
        complexity: TaskComplexity = TaskComplexity.LOW,
        system_prompt: str | None = None,
    ) -> str:
        target = self._task_router.decide(complexity)

        if target == "api":
            try:
                return self.api.chat(user_message, system_prompt)
            except Exception:
                logger.warning("API fallback failed, trying local")
                return self._local.chat(user_message, system_prompt)

        return self._local.chat(user_message, system_prompt)

    def get_engine(
        self, complexity: TaskComplexity = TaskComplexity.LOW,
    ) -> BaseLLMEngine:
        """현재 조건에 맞는 엔진 인스턴스를 반환합니다."""
        target = self._task_router.decide(complexity)
        if target == "api":
            return self.api
        return self._local

    def reset(self) -> None:
        self._local.reset()
        if self._api is not None:
            self._api.reset()
