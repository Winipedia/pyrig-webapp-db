"""Test module."""

from pyrig_webapp_db import models
from pyrig_webapp_db.rig.configs.models_init import ModelsInitConfigFile


class TestModelsInitConfigFile:
    """Test class."""

    def test_copy_module(self) -> None:
        """Test method."""
        assert ModelsInitConfigFile.I.copy_module() is models
        assert models.__doc__ == "Database models."
