"""Project entry point."""

import reflex as rx

from pyrig_webapp_db.example import ExampleState, example


def index() -> rx.Component:
    """A simple page."""
    return rx.el.p(
        "Hello, World! Check out the ",
        rx.link("Example", href="/example"),
        ".",
    )


app = rx.App()
app.add_page(index)
app.add_page(example, on_load=ExampleState.example_text)
