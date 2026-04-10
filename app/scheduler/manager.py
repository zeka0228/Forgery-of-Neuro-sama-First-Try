"""스케줄 관리 모듈 (골격).

일정 등록, 조회, 알림을 관리합니다.
"""

from __future__ import annotations

import json
import logging
import os
from datetime import datetime
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)

DATA_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "data"
)
SCHEDULE_FILE = os.path.join(DATA_DIR, "schedules.json")


@dataclass
class Schedule:
    title: str
    datetime_str: str
    created_at: str = field(default_factory=lambda: datetime.now().isoformat())


class ScheduleManager:
    """일정을 관리합니다."""

    def add(self, title: str, datetime_str: str) -> Schedule:
        schedules = self._load()
        entry = Schedule(title=title, datetime_str=datetime_str)
        schedules.append(entry.__dict__)
        self._save(schedules)
        return entry

    def list_upcoming(self) -> list[dict]:
        return self._load()

    def _load(self) -> list[dict]:
        if os.path.exists(SCHEDULE_FILE):
            with open(SCHEDULE_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        return []

    def _save(self, data: list[dict]) -> None:
        os.makedirs(DATA_DIR, exist_ok=True)
        with open(SCHEDULE_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
