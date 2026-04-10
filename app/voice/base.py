"""TTS 엔진 공통 인터페이스."""

from __future__ import annotations

from abc import ABC, abstractmethod


class BaseTTSEngine(ABC):
    """모든 TTS 엔진이 구현해야 하는 인터페이스."""

    @abstractmethod
    def synthesize(self, text: str) -> str:
        """텍스트를 음성 파일로 변환하고 파일 경로를 반환합니다."""
        ...
