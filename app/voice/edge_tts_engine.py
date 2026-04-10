"""Microsoft Edge TTS 엔진."""

from __future__ import annotations

import asyncio
import os
import uuid

import edge_tts

from config.settings import settings
from .base import BaseTTSEngine

STATIC_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "static"
)


class EdgeTTSEngine(BaseTTSEngine):
    """Edge TTS를 사용하는 기본 음성 합성 엔진."""

    def __init__(self, voice: str | None = None) -> None:
        self.voice = voice or settings.tts_voice

    async def _synthesize(self, text: str) -> str:
        os.makedirs(STATIC_DIR, exist_ok=True)
        filename = f"tts_{uuid.uuid4().hex[:8]}.mp3"
        filepath = os.path.join(STATIC_DIR, filename)

        communicate = edge_tts.Communicate(text, self.voice)
        await communicate.save(filepath)
        return filepath

    def synthesize(self, text: str) -> str:
        return asyncio.run(self._synthesize(text))
