from pydantic import BaseModel


class SendEmailRequest(BaseModel):
    to_email: str
    subject: str
    body: str
    content_type: str = "text"
    
    

class TemplateEmailRequest(BaseModel):
    to_email: str
    template_name: str
    name: str
    otp: str | None = None