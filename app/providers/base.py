from abc import ABC, abstractmethod


class BaseEmailProvider(ABC):

    @abstractmethod
    def send_email(
        self,
        to_email,
        subject,
        body,
        content_type="text"
    ):
        pass