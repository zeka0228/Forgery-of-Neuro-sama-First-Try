"""문서 작성 액션 (골격)."""

from __future__ import annotations

import os
from .base import BaseAction

OUTPUT_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "output"
)


class WriteDocumentAction(BaseAction):
    @property
    def name(self) -> str:
        return "write_document"

    def execute(self, filename: str, content: str, **kwargs) -> str:
        try:
            os.makedirs(OUTPUT_DIR, exist_ok=True)
            filepath = os.path.join(OUTPUT_DIR, filename)
            with open(filepath, "w", encoding="utf-8") as f:
                f.write(content)
            return f"문서를 저장했습니다: {filepath}"
        except Exception as e:
            return f"문서 저장 실패: {e}"
