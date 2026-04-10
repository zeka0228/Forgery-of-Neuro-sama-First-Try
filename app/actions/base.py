from abc import ABC, abstractmethod


class BaseAction(ABC):
    """모든 액션의 기본 클래스"""

    @property
    @abstractmethod
    def name(self) -> str:
        """액션 이름 (LLM이 호출할 때 사용)"""
        ...

    @abstractmethod
    def execute(self, **params) -> str:
        """액션을 실행하고 결과 메시지를 반환합니다."""
        ...
