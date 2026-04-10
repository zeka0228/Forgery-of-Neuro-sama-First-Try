"""게임 감지 모듈 (골격).

화면 또는 윈도우 타이틀을 기반으로 현재 실행 중인 게임을 식별합니다.
"""

from __future__ import annotations

import logging

logger = logging.getLogger(__name__)


class GameDetector:
    """게임을 감지하고 해당 LoRA 어댑터 이름을 반환합니다."""

    def __init__(self) -> None:
        self._game_lora_map: dict[str, str] = {}

    def register_game(self, game_name: str, lora_name: str) -> None:
        """게임 이름과 LoRA 어댑터를 매핑합니다."""
        self._game_lora_map[game_name] = lora_name

    def detect_from_title(self, window_title: str) -> str | None:
        """윈도우 타이틀에서 게임을 감지합니다."""
        title_lower = window_title.lower()
        for game_name in self._game_lora_map:
            if game_name.lower() in title_lower:
                return game_name
        return None

    def get_lora(self, game_name: str) -> str | None:
        """게임에 매핑된 LoRA 이름을 반환합니다."""
        return self._game_lora_map.get(game_name)
