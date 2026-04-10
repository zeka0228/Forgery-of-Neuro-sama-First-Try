import gradio as gr
from app.chatbot import ChatBot

bot = ChatBot()


def respond(message: str, chat_history: list):
    """Gradio 챗 핸들러."""
    text, audio_path, _action_result = bot.respond(message)
    chat_history.append((message, text))
    return "", chat_history, audio_path


def reset_chat():
    bot.reset()
    return [], None


def create_ui() -> gr.Blocks:
    with gr.Blocks(title="AI Assistant", theme=gr.themes.Soft()) as demo:
        gr.Markdown("# AI Assistant\n음성 응답 | 메일 전송 | 문서 작성 | 일정 관리")

        chatbox = gr.Chatbot(label="대화", height=480)

        with gr.Row():
            msg_input = gr.Textbox(
                placeholder="메시지를 입력하세요...",
                scale=4,
                show_label=False,
            )
            send_btn = gr.Button("전송", variant="primary", scale=1)

        audio_output = gr.Audio(label="음성 응답", autoplay=True)
        clear_btn = gr.Button("대화 초기화")

        send_btn.click(
            respond,
            inputs=[msg_input, chatbox],
            outputs=[msg_input, chatbox, audio_output],
        )
        msg_input.submit(
            respond,
            inputs=[msg_input, chatbox],
            outputs=[msg_input, chatbox, audio_output],
        )
        clear_btn.click(reset_chat, outputs=[chatbox, audio_output])

    return demo
