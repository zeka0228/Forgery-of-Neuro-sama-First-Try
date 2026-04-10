from app.llm import LLMRouter, BaseLLMEngine
from app.voice import EdgeTTSEngine, VoiceStyleManager
from app.actions import ActionRegistry, create_default_registry
from app.core import event_bus


class ChatBot:
    """LLM + TTS + Action을 통합하는 챗봇 오케스트레이터."""

    def __init__(self) -> None:
        self.llm = LLMRouter()
        self.tts = EdgeTTSEngine()
        self.actions: ActionRegistry = create_default_registry()
        self.style_manager = VoiceStyleManager()

    def respond(self, user_message: str) -> tuple[str, str | None, str | None]:
        """사용자 메시지를 처리하고 (텍스트, 오디오경로, 액션결과)를 반환합니다."""
        event_bus.emit("chat:user_message", message=user_message)

        # 1. 페르소나 프롬프트 구성
        persona = self.style_manager.get_persona_prompt()
        system_prompt = None
        if persona:
            from app.llm.prompts import SYSTEM_PROMPT
            system_prompt = f"{SYSTEM_PROMPT}\n\n{persona}"

        # 2. LLM 응답 생성
        raw_response = self.llm.chat(user_message, system_prompt=system_prompt)

        # 3. 액션 파싱
        action_name, params, display_text = BaseLLMEngine.parse_action(raw_response)

        # 4. 액션 실행
        action_result = None
        if action_name and params:
            action_result = self.actions.execute(action_name, **params)
            display_text = f"{display_text}\n\n[실행 결과] {action_result}"

        # 5. TTS 생성
        tts_text = display_text.split("\n\n[실행 결과]")[0] if action_result else display_text
        try:
            # 스타일 매니저에 음성이 지정되어 있으면 사용
            voice_override = self.style_manager.get_tts_voice()
            if voice_override:
                self.tts.voice = voice_override
            audio_path = self.tts.synthesize(tts_text)
        except Exception:
            audio_path = None

        event_bus.emit("chat:response", text=display_text, audio=audio_path)
        return display_text, audio_path, action_result

    def reset(self) -> None:
        self.llm.reset()
