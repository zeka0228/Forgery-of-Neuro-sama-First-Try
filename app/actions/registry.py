from .base import BaseAction
from .gmail_action import SendEmailAction
from .document_action import WriteDocumentAction
from .schedule_action import AddScheduleAction, ListScheduleAction


class ActionRegistry:
    """액션을 등록하고 이름으로 실행하는 레지스트리."""

    def __init__(self) -> None:
        self._actions: dict[str, BaseAction] = {}

    def register(self, action: BaseAction) -> None:
        self._actions[action.name] = action

    def execute(self, name: str, **params) -> str:
        action = self._actions.get(name)
        if not action:
            return f"알 수 없는 액션: {name}"
        return action.execute(**params)

    @property
    def available_actions(self) -> list[str]:
        return list(self._actions.keys())


def create_default_registry() -> ActionRegistry:
    """기본 액션들이 등록된 레지스트리를 생성합니다."""
    registry = ActionRegistry()
    registry.register(SendEmailAction())
    registry.register(WriteDocumentAction())
    registry.register(AddScheduleAction())
    registry.register(ListScheduleAction())
    return registry
