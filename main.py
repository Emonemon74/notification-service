from fastapi import FastAPI

from app.api.email import (
    router
)

app = FastAPI()

app.include_router(router)