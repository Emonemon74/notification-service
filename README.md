# Notification Service

A small FastAPI service for sending plain text, HTML, and template-based emails through either SMTP or Resend.

## Features

- Health check endpoint
- Send custom plain text or HTML emails
- Send predefined Jinja2 template emails
- Switch between SMTP and Resend from `config.yaml`
- Local development with `uv`
- Optional Docker and PM2 runtime files

## Requirements

- Python 3.13 or newer, as declared in `pyproject.toml`
- `uv` for dependency management
- SMTP credentials or a Resend API key

## Configuration

Create a local config file from the example:

```bash
cp config.example.yaml config.yaml
```

The application loads `config.yaml` from the project root. With the current code, the provider key should be named `default_email_provider`:

```yaml
default_email_provider: smtp

smtp:
  host: smtp.gmail.com
  port: 587
  username: example@gmail.com
  password: your_app_password
  from_email: example@gmail.com

resend:
  api_key: re_xxxxxxxxx
  from_email: onboarding@resend.dev
```

Set `default_email_provider` to either `smtp` or `resend`.

For Gmail SMTP, use an app password rather than your normal account password.

## Run Locally

Install dependencies and start the development server:

```bash
uv sync
uv run uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

Interactive API docs are available at:

```text
http://127.0.0.1:8000/docs
```

You can also use the Makefile:

```bash
make dev
```

## API Endpoints

### Health Check

```http
GET /health
```

Example:

```bash
curl http://127.0.0.1:8000/health
```

Response:

```json
{
  "status": "healthy"
}
```

### Send Email

```http
POST /send-email
```

Request body:

```json
{
  "to_email": "user@example.com",
  "subject": "Hello",
  "body": "This is a test email.",
  "content_type": "text"
}
```

Use `"content_type": "html"` when sending an HTML body.

Example:

```bash
curl -X POST http://127.0.0.1:8000/send-email \
  -H "Content-Type: application/json" \
  -d '{
    "to_email": "user@example.com",
    "subject": "Hello",
    "body": "This is a test email.",
    "content_type": "text"
  }'
```

### Send Template Email

```http
POST /send-template-email
```

Supported templates:

- `otp`
- `welcome`

OTP email example:

```bash
curl -X POST http://127.0.0.1:8000/send-template-email \
  -H "Content-Type: application/json" \
  -d '{
    "to_email": "user@example.com",
    "template_name": "otp",
    "name": "Alex",
    "otp": "123456"
  }'
```

Welcome email example:

```bash
curl -X POST http://127.0.0.1:8000/send-template-email \
  -H "Content-Type: application/json" \
  -d '{
    "to_email": "user@example.com",
    "template_name": "welcome",
    "name": "Alex"
  }'
```

Templates are stored in `app/templates`.

## Run With PM2

Start the service with PM2:

```bash
make start
```

Restart, stop, or delete the PM2 process:

```bash
make restart
make stop
make delete
```

The PM2 app name is `fastapi-app`.

## Run With Docker

Build the image:

```bash
docker build -t notification-service .
```

Run the container:

```bash
docker run --rm -p 8000:8000 notification-service
```

Note: the current `Dockerfile` uses `python:3.11-slim`, while `pyproject.toml` requires Python 3.13 or newer. Update the Docker base image to a Python 3.13 image if you want the container to match the project requirement.

## Project Structure

```text
.
├── app
│   ├── api
│   │   └── email.py
│   ├── config
│   │   └── loader.py
│   ├── models
│   │   ├── config.py
│   │   └── email.py
│   ├── providers
│   │   ├── factory.py
│   │   ├── resend.py
│   │   └── smtp.py
│   ├── services
│   │   └── email_service.py
│   └── templates
│       ├── otp.html
│       └── welcome.html
├── main.py
├── pyproject.toml
└── uv.lock
```

## Troubleshooting

- `config.yaml` not found: create it in the project root.
- Config validation fails: make sure the provider key is `default_email_provider`.
- SMTP authentication fails: verify host, port, username, from address, and app password.
- Resend send fails: verify the API key and sender address.
- Import or dependency errors: run `uv sync` again.
