"""Example page."""

import reflex as rx
from sqlmodel import select

from pyrig_webapp_db.models.example import Example


def example() -> rx.Component:
    """Example page."""
    return rx.el.p(ExampleState.result)


class ExampleState(rx.State):
    """State for the example page."""

    result = ""

    @rx.event
    def example_text(self) -> None:
        """Fetch or create an example text."""
        text = "This is an example."
        with rx.session() as session:
            item: Example | None = session.exec(
                select(Example).where(Example.text == text),
            ).first()
            if item is None:
                item = Example(text=text)
                session.add(item)
                session.commit()
                session.refresh(item)
        self.result = item.text
