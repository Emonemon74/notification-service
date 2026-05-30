from fastapi import APIRouter

from jinja2 import (
    Environment,
    FileSystemLoader
)

from app.models.email import (
    SendEmailRequest,
    TemplateEmailRequest
)

from app.services.email_service import (
    EmailService
)

router = APIRouter()

template_env = Environment(
    loader=FileSystemLoader(
        "app/templates"
    )
)


@router.get("/health")
def health_check():

    return {
        "status": "healthy"
    }


@router.post("/send-email")
def send_email(
    data: SendEmailRequest
):

    service = EmailService()

    response = service.send_email(
        to_email=data.to_email,
        subject=data.subject,
        body=data.body,
        content_type=data.content_type
    )

    return response


@router.post("/send-template-email")
def send_template_email(
    data: TemplateEmailRequest
):

    service = EmailService()

    if data.template_name == "otp":

        template = template_env.get_template(
            "otp.html"
        )

        html_body = template.render(
            name=data.name,
            otp=data.otp
        )

        return service.send_email(
            to_email=data.to_email,
            subject="Your OTP Code",
            body=html_body,
            content_type="html"
        )

    if data.template_name == "welcome":

        template = template_env.get_template(
            "welcome.html"
        )

        html_body = template.render(
            name=data.name
        )

        return service.send_email(
            to_email=data.to_email,
            subject="Welcome",
            body=html_body,
            content_type="html"
        )

    return {
        "message": "Invalid template"
    }