from pydantic import BaseModel


class SMTPConfig(BaseModel):
    host: str
    port: int
    username: str
    password: str
    from_email: str


class ResendConfig(BaseModel):
    api_key: str
    from_email: str


class AppConfig(BaseModel):
    default_email_provider: str
    smtp: SMTPConfig
    resend: ResendConfig