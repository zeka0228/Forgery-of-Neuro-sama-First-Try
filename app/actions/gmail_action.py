import base64
import os
from email.mime.text import MIMEText

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

from config import settings
from .base import BaseAction

SCOPES = ["https://www.googleapis.com/auth/gmail.send"]


def _get_gmail_service():
    """Gmail API 서비스 객체를 생성합니다."""
    creds = None

    if os.path.exists(settings.gmail_token_path):
        creds = Credentials.from_authorized_user_file(settings.gmail_token_path, SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                settings.gmail_credentials_path, SCOPES
            )
            creds = flow.run_local_server(port=0)

        with open(settings.gmail_token_path, "w") as token:
            token.write(creds.to_json())

    return build("gmail", "v1", credentials=creds)


class SendEmailAction(BaseAction):
    @property
    def name(self) -> str:
        return "send_email"

    def execute(self, to: str, subject: str, body: str, **kwargs) -> str:
        try:
            service = _get_gmail_service()

            message = MIMEText(body)
            message["to"] = to
            message["from"] = settings.gmail_sender
            message["subject"] = subject

            raw = base64.urlsafe_b64encode(message.as_bytes()).decode()
            service.users().messages().send(
                userId="me", body={"raw": raw}
            ).execute()

            return f"메일을 {to}에게 성공적으로 보냈습니다."
        except FileNotFoundError:
            return "Gmail 인증 파일(credentials.json)이 없습니다. config/ 폴더에 배치해주세요."
        except Exception as e:
            return f"메일 전송 실패: {e}"
