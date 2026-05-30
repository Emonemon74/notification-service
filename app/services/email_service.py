from app.providers.factory import (
    get_email_provider
)


class EmailService:

    def __init__(self):

        self.provider = get_email_provider()

    def send_email(
        self,
        to_email,
        subject,
        body,
        content_type="text"
    ):

        return self.provider.send_email(
            to_email=to_email,
            subject=subject,
            body=body,
            content_type=content_type
        )