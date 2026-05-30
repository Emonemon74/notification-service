import resend

from app.providers.base import (
    BaseEmailProvider
)


class ResendProvider(BaseEmailProvider):

    def __init__(self, config):

        self.config = config

        resend.api_key = config.api_key

    def send_email(
        self,
        to_email,
        subject,
        body,
        content_type="text"
    ):

        params = {
            "from": self.config.from_email,
            "to": [to_email],
            "subject": subject,
        }

        if content_type == "html":

            params["html"] = body

        else:

            params["text"] = body

        response = resend.Emails.send(params)

        return {
            "status": 200,
            "response": response
        }