"""VRAM / RAM 사용량 추적."""

from __future__ import annotations

import logging
import subprocess
import psutil
from dataclasses import dataclass

from config.settings import settings

logger = logging.getLogger(__name__)


@dataclass
class MemorySnapshot:
    vram_used_mb: float
    vram_total_mb: float
    ram_used_mb: float
    ram_total_mb: float

    @property
    def vram_free_mb(self) -> float:
        return self.vram_total_mb - self.vram_used_mb

    @property
    def ram_free_mb(self) -> float:
        return self.ram_total_mb - self.ram_used_mb

    @property
    def vram_usage_pct(self) -> float:
        if self.vram_total_mb == 0:
            return 0.0
        return (self.vram_used_mb / self.vram_total_mb) * 100

    @property
    def ram_usage_pct(self) -> float:
        if self.ram_total_mb == 0:
            return 0.0
        return (self.ram_used_mb / self.ram_total_mb) * 100


class MemoryTracker:
    """GPU VRAM과 시스템 RAM 사용량을 추적합니다."""

    def snapshot(self) -> MemorySnapshot:
        vram_used, vram_total = self._get_vram()
        ram = psutil.virtual_memory()

        snap = MemorySnapshot(
            vram_used_mb=vram_used,
            vram_total_mb=vram_total,
            ram_used_mb=ram.used / (1024 ** 2),
            ram_total_mb=ram.total / (1024 ** 2),
        )

        if snap.vram_used_mb > settings.vram_warn_threshold_mb:
            logger.warning(
                "VRAM usage high: %.0f / %.0f MB", snap.vram_used_mb, snap.vram_total_mb
            )
        if snap.ram_used_mb > settings.ram_warn_threshold_mb:
            logger.warning(
                "RAM usage high: %.0f / %.0f MB", snap.ram_used_mb, snap.ram_total_mb
            )

        return snap

    def _get_vram(self) -> tuple[float, float]:
        """nvidia-smi로 VRAM 사용량을 조회합니다."""
        try:
            result = subprocess.run(
                [
                    "nvidia-smi",
                    "--query-gpu=memory.used,memory.total",
                    "--format=csv,noheader,nounits",
                ],
                capture_output=True,
                text=True,
                timeout=5,
            )
            if result.returncode == 0:
                line = result.stdout.strip().split("\n")[0]
                used, total = (float(x.strip()) for x in line.split(","))
                return used, total
        except (FileNotFoundError, subprocess.TimeoutExpired, ValueError):
            logger.debug("nvidia-smi unavailable")
        return 0.0, 0.0


memory_tracker = MemoryTracker()
