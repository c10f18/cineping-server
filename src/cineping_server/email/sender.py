import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from cineping_server.config import settings


class EmailSender:
    """SMTP 이메일 발송"""

    @staticmethod
    def send(to: str, subject: str, html_body: str) -> bool:
        """이메일 발송. 성공 시 True"""
        if not settings.smtp_user:
            # 1. SMTP 미설정 시 로그만 남김
            print(f"[EMAIL] to={to}, subject={subject}")
            return True

        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"] = f"{settings.smtp_from_name} <{settings.smtp_from}>"
        msg["To"] = to
        msg.attach(MIMEText(html_body, "html"))

        try:
            with smtplib.SMTP(settings.smtp_host, settings.smtp_port) as server:
                server.starttls()
                server.login(settings.smtp_user, settings.smtp_password)
                server.sendmail(settings.smtp_from, to, msg.as_string())
            return True
        except Exception as e:
            print(f"[EMAIL ERROR] {e}")
            return False
