"""Configuration for database migration packages and Alembic."""

from pathlib import Path
from typing import override

import alembic
from pyrig.core.resources import resource_content
from pyrig.rig.configs.base.python import InitConfigFile, PythonConfigFile
from pyrig.rig.configs.base.string_ import StringConfigFile

from pyrig_webapp_db.rig import resources
from pyrig_webapp_db.rig.tools.database import Database


class DatabaseMigratorConfigFile(StringConfigFile):
    """Configure Alembic's migration environment location."""

    @override
    def content(self) -> str:
        """Return the minimum required Alembic configuration."""
        return f"""[{Database.I.migrator()}]
script_location = %(here)s/{Database.I.migrator_dir()}
"""

    @override
    def extension(self) -> str:
        """Return the INI file extension."""
        return "ini"

    @override
    def parent_path(self) -> Path:
        """Return the project root."""
        return Path()

    @override
    def stem(self) -> str:
        """Return the configuration stem."""
        return Database.I.migrator()


class MigrationEnvironmentConfigFile(PythonConfigFile):
    """Generate the Reflex Alembic environment from the bundled resource."""

    @override
    def content(self) -> str:
        """Return the bundled migration environment source."""
        return resource_content("migration_env", resources)

    @override
    def parent_path(self) -> Path:
        """Return the migration environment directory."""
        return Database.I.migrator_dir()

    @override
    def stem(self) -> str:
        """Return the environment module stem."""
        return "env"


class MigrationRevisionTemplateConfigFile(StringConfigFile):
    """Configure Alembic's migration revision template."""

    @override
    def content(self) -> str:
        """Return Alembic's generic migration revision template."""
        return resource_content(
            f"templates/generic/{self.filename()}",
            alembic,
        )

    @override
    def extension(self) -> str:
        """Return the Mako template extension."""
        return "mako"

    @override
    def parent_path(self) -> Path:
        """Return the migration environment directory."""
        return Database.I.migrator_dir()

    @override
    def stem(self) -> str:
        """Return the revision template stem."""
        return "script.py"


class MigrationRevisionsInitConfigFile(InitConfigFile):
    """Generate the migration revisions package initializer."""

    @override
    def content(self) -> str:
        """Return the migration revisions package docstring."""
        return '"""Migration revisions."""\n'

    @override
    def parent_path(self) -> Path:
        """Return the migration revisions package directory."""
        return Database.I.migrator_dir() / "versions"


class MigrationsInitConfigFile(InitConfigFile):
    """Generate the migrations package initializer."""

    @override
    def content(self) -> str:
        """Return the migrations package docstring."""
        return '"""Database migrations."""\n'

    @override
    def parent_path(self) -> Path:
        """Return the migrations package directory."""
        return Database.I.migrator_dir()
