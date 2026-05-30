import yaml

from app.models.config import (
    AppConfig
)


def load_config():

    with open("config.yaml", "r") as file:

        data = yaml.safe_load(file)

    return AppConfig(**data)