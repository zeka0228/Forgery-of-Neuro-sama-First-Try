"""스케줄 관리 액션 (골격)."""

from __future__ import annotations

import json
import os
from datetime import datetime

from .base import BaseAction

SCHEDULE_DB = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "data", "schedules.json"
)


class AddScheduleAction(BaseAction):
    @property
    def name(self) -> str:
        return "add_schedule"

    def execute(self, title: str, datetime_str: str, **kwargs) -> str:
        try:
            schedules = self._load()
            schedules.append({
                "title": title,
                "datetime": datetime_str,
                "created_at": datetime.now().isoformat(),
            })
            self._save(schedules)
            return f"일정을 추가했습니다: {title} ({datetime_str})"
        except Exception as e:
            return f"일정 추가 실패: {e}"

    def _load(self) -> list[dict]:
        if os.path.exists(SCHEDULE_DB):
            with open(SCHEDULE_DB, "r", encoding="utf-8") as f:
                return json.load(f)
        return []

    def _save(self, schedules: list[dict]) -> None:
        os.makedirs(os.path.dirname(SCHEDULE_DB), exist_ok=True)
        with open(SCHEDULE_DB, "w", encoding="utf-8") as f:
            json.dump(schedules, f, ensure_ascii=False, indent=2)


class ListScheduleAction(BaseAction):
    @property
    def name(self) -> str:
        return "list_schedule"

    def execute(self, **kwargs) -> str:
        schedules = AddScheduleAction()._load()
        if not schedules:
            return "등록된 일정이 없습니다."
        lines = [f"- {s['title']} ({s['datetime']})" for s in schedules]
        return "현재 일정:\n" + "\n".join(lines)
