from app.config.loader import (
    load_config
)

from app.providers.smtp import (
    SMTPProvider
)

from app.providers.resend import (
    ResendProvider
)


def get_email_provider():

    config = load_config()

    if config.default_email_provider == "smtp":

        return SMTPProvider(
            config.smtp
        )

    if config.default_email_provider == "resend":

        return ResendProvider(
            config.resend
        )

    raise ValueError(
        "Invalid provider"
    )