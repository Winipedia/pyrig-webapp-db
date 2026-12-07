"""Test module."""

import pytest
import reflex as rx
from sqlalchemy import create_engine
from sqlmodel import Session, select

from pyrig_webapp_db.example import ExampleState, example
from pyrig_webapp_db.models.example import Example


def test_example() -> None:
    """Test function."""
    assert isinstance(example(), rx.Component)


class TestExampleState:
    """Test class."""

    def test_example_text(self, monkeypatch: pytest.MonkeyPatch) -> None:
        """Create an example once and reuse it on subsequent calls."""
        engine = create_engine("sqlite://")
        Example.metadata.create_all(engine)
        monkeypatch.setattr(rx, "session", lambda: Session(engine))
        state = ExampleState(_reflex_internal_init=True)  # ty: ignore[unknown-argument]

        ExampleState.example_text.fn(state)
        ExampleState.example_text.fn(state)

        assert state.result == "This is an example."
        with Session(engine) as session:
            examples = session.exec(select(Example)).all()
            assert len(examples) == 1
            assert examples[0].text == "This is an example."
        engine.dispose()
