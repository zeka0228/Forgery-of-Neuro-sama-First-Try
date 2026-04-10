"""태스크 복잡도에 따라 로컬 LLM / API를 선택하는 라우터."""

from __future__ import annotations

import logging
from enum import Enum

from .memory_tracker import memory_tracker

logger = logging.getLogger(__name__)


class TaskComplexity(Enum):
    LOW = "low"          # 일상 대화, 짧은 응답
    MEDIUM = "medium"    # 메일 작성, 요약
    HIGH = "high"        # 긴 문서, 복잡한 분석


class TaskRouter:
    """VRAM 상태와 태스크 복잡도를 기반으로 엔진을 선택합니다."""

    VRAM_MIN_LOCAL_MB = 4000  # 로컬 추론에 최소 필요한 여유 VRAM

    def decide(self, complexity: TaskComplexity = TaskComplexity.LOW) -> str:
        """'local' 또는 'api'를 반환합니다."""
        snap = memory_tracker.snapshot()

        # VRAM 부족 → 무조건 API
        if snap.vram_free_mb < self.VRAM_MIN_LOCAL_MB:
            logger.info(
                "VRAM insufficient (%.0f MB free) → routing to API",
                snap.vram_free_mb,
            )
            return "api"

        # 복잡도 높음 → API 권장
        if complexity == TaskComplexity.HIGH:
            logger.info("High complexity task → routing to API")
            return "api"

        return "local"
