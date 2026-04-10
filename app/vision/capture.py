"""화면 캡처 수신 모듈 (골격).

게이밍 노트북에서 WebSocket으로 전송된 프레임을 수신합니다.
"""

from __future__ import annotations

import logging
from typing import Callable

logger = logging.getLogger(__name__)

FrameCallback = Callable[[bytes], None]


class FrameCapture:
    """프레임 수신 서버 인터페이스."""

    def __init__(self, host: str = "0.0.0.0", port: int = 9000) -> None:
        self.host = host
        self.port = port
        self._callbacks: list[FrameCallback] = []

    def on_frame(self, callback: FrameCallback) -> None:
        """프레임 수신 시 호출될 콜백을 등록합니다."""
        self._callbacks.append(callback)

    async def start(self) -> None:
        """WebSocket 서버를 시작합니다. (Phase 2에서 구현)"""
        logger.info("FrameCapture server starting on %s:%d", self.host, self.port)
        raise NotImplementedError("Phase 2에서 구현 예정")

    def _dispatch(self, frame_data: bytes) -> None:
        for cb in self._callbacks:
            try:
                cb(frame_data)
            except Exception:
                logger.exception("Frame callback error")
