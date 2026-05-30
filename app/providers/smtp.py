import smtplib

from email.message import EmailMessage

from app.providers.base import (
    BaseEmailProvider
)


class SMTPProvider(BaseEmailProvider):

    def __init__(self, config):

        self.config = config

    def send_email(
        self,
        to_email,
        subject,
        body,
        content_type="text"
    ):

        msg = EmailMessage()

        msg["Subject"] = subject
        msg["From"] = self.config.from_email
        msg["To"] = to_email

        if content_type == "html":

            msg.add_alternative(
                body,
                subtype="html"
            )

        else:

            msg.set_content(body)

        try:

            server = smtplib.SMTP(
                self.config.host,
                self.config.port
            )

            server.starttls()

            server.login(
                self.config.username,
                self.config.password
            )

            server.send_message(msg)

            server.quit()

            return {
                "status": 200,
                "message": "SMTP email sent successfully"
            }

        except Exception as e:

            return {
                "status": 500,
                "error": str(e)
            }