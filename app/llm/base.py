"""LLM 엔진 공통 인터페이스."""

from __future__ import annotations

import json
import re
from abc import ABC, abstractmethod


class BaseLLMEngine(ABC):
    """모든 LLM 엔진이 구현해야 하는 인터페이스."""

    def __init__(self) -> None:
        self.history: list[dict] = []

    @abstractmethod
    def chat(self, user_message: str, system_prompt: str | None = None) -> str:
        """사용자 메시지에 대한 응답을 생성합니다."""
        ...

    def reset(self) -> None:
        """대화 히스토리를 초기화합니다."""
        self.history.clear()

    @staticmethod
    def parse_action(text: str) -> tuple[str | None, dict | None, str]:
        """응답에서 [ACTION: name]({params}) 패턴을 파싱합니다.

        Returns:
            (action_name, params, clean_text)
        """
        pattern = r"\[ACTION:\s*(\w+)\]\((\{.*?\})\)"
        match = re.search(pattern, text, re.DOTALL)

        if match:
            action_name = match.group(1)
            try:
                params = json.loads(match.group(2))
            except json.JSONDecodeError:
                return None, None, text

            clean_text = text[: match.start()].strip()
            if not clean_text:
                clean_text = f"'{action_name}' 작업을 실행합니다."
            return action_name, params, clean_text

        return None, None, text
