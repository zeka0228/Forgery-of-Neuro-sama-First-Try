from app.ui.web import create_ui
from config import settings


def main():
    demo = create_ui()
    demo.launch(server_name=settings.web_host, server_port=settings.web_port)


if __name__ == "__main__":
    main()
