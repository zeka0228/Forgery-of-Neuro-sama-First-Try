"""캐릭터 말투 및 음성 스타일 관리."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class VoiceStyle:
    """캐릭터 음성 스타일 프로필."""
    name: str
    persona_prompt: str          # 말투 지시 프롬프트
    tts_voice: str | None = None # TTS 보이스 오버라이드 (없으면 기본값)
    example_dialogues: list[str] = field(default_factory=list)


class VoiceStyleManager:
    """캐릭터 스타일을 등록하고 전환합니다."""

    def __init__(self) -> None:
        self._styles: dict[str, VoiceStyle] = {}
        self._active: str | None = None

    def register(self, style: VoiceStyle) -> None:
        self._styles[style.name] = style

    def set_active(self, name: str) -> None:
        if name not in self._styles:
            raise ValueError(f"Unknown voice style: {name}")
        self._active = name

    @property
    def active_style(self) -> VoiceStyle | None:
        if self._active is None:
            return None
        return self._styles.get(self._active)

    def get_persona_prompt(self) -> str:
        """현재 활성 스타일의 페르소나 프롬프트를 반환합니다."""
        style = self.active_style
        if style is None:
            return ""
        examples = "\n".join(f"- {d}" for d in style.example_dialogues)
        prompt = style.persona_prompt
        if examples:
            prompt += f"\n\n대화 예시:\n{examples}"
        return prompt

    def get_tts_voice(self) -> str | None:
        """현재 활성 스타일의 TTS 보이스를 반환합니다."""
        style = self.active_style
        return style.tts_voice if style else None
