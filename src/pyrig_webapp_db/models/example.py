"""Example model."""

from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy_abstractions.models import Model


class Example(Model):
    """Example model."""

    text: Mapped[str] = mapped_column()
