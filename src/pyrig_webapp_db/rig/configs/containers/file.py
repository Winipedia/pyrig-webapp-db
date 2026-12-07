"""Containerfile configuration management."""

from pathlib import Path
from typing import override

from pyrig_webapp.rig.configs.containers.file import (
    ContainerfileConfigFile as BaseContainerfileConfigFile,
)

from pyrig_webapp_db.rig.configs.migrations import DatabaseMigratorConfigFile
from pyrig_webapp_db.rig.tools.database import Database


class ContainerfileConfigFile(BaseContainerfileConfigFile):
    """Configure a container image that runs the Reflex application."""

    @override
    def required_dirs(self) -> tuple[Path, ...]:
        """Add the migrations directory to the required directories."""
        return (
            *super().required_dirs(),
            Database.I.migrator_dir(),
        )

    @override
    def required_files(self) -> tuple[Path, ...]:
        """Add the `alembic.ini` file to the required files."""
        return (
            *super().required_files(),
            DatabaseMigratorConfigFile.I.path(),
        )
