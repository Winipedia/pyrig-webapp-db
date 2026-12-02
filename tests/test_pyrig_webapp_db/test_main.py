"""Test module."""

import reflex as rx

from pyrig_webapp_db.main import index


def test_index() -> None:
    """Test function."""
    assert isinstance(index(), rx.Component)
