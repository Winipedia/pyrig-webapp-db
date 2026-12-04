"""Configuration for the generated database models package."""

from types import ModuleType
from typing import override

from pyrig.rig.configs.base.init import CopyInitDocstringConfigFile

from pyrig_webapp_db import models


class ModelsInitConfigFile(CopyInitDocstringConfigFile):
    """Generate a package initializer for the database models."""

    @override
    def copy_module(self) -> ModuleType:
        """Return the database models package module."""
        return models
