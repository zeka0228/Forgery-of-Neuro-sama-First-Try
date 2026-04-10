"""프레임 분석 및 이벤트 감지 모듈 (골격).

캡처된 프레임을 분석하여 변화 감지, 능동 반응 판단을 수행합니다.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class AnalysisResult:
    has_significant_change: bool
    description: str
    should_react: bool


class FrameAnalyzer:
    """프레임 변화를 감지하고 LLM에게 전달할지 판단합니다."""

    def __init__(self, change_threshold: float = 0.15) -> None:
        self.change_threshold = change_threshold
        self._prev_frame: bytes | None = None

    def analyze(self, frame_data: bytes) -> AnalysisResult:
        """프레임을 분석합니다. (Phase 2에서 구현)"""
        raise NotImplementedError("Phase 2에서 구현 예정")
