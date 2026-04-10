"""모듈 간 느슨한 결합을 위한 이벤트 버스."""

from __future__ import annotations

import asyncio
import logging
from collections import defaultdict
from typing import Any, Callable

logger = logging.getLogger(__name__)

Listener = Callable[..., Any]


class EventBus:
    """동기/비동기 이벤트를 발행·구독하는 경량 버스."""

    def __init__(self) -> None:
        self._listeners: dict[str, list[Listener]] = defaultdict(list)

    def on(self, event: str, listener: Listener) -> None:
        """이벤트 리스너를 등록합니다."""
        self._listeners[event].append(listener)

    def off(self, event: str, listener: Listener) -> None:
        """이벤트 리스너를 제거합니다."""
        try:
            self._listeners[event].remove(listener)
        except ValueError:
            pass

    def emit(self, event: str, *args: Any, **kwargs: Any) -> None:
        """이벤트를 동기적으로 발행합니다."""
        for listener in self._listeners.get(event, []):
            try:
                result = listener(*args, **kwargs)
                if asyncio.iscoroutine(result):
                    logger.warning(
                        "async listener %s called via sync emit — use emit_async",
                        listener.__name__,
                    )
            except Exception:
                logger.exception("Event listener error [%s]", event)

    async def emit_async(self, event: str, *args: Any, **kwargs: Any) -> None:
        """이벤트를 비동기적으로 발행합니다."""
        for listener in self._listeners.get(event, []):
            try:
                result = listener(*args, **kwargs)
                if asyncio.iscoroutine(result):
                    await result
            except Exception:
                logger.exception("Async event listener error [%s]", event)


# 글로벌 싱글턴
event_bus = EventBus()
