"""Test module."""

from difflib import SequenceMatcher
from pathlib import Path

import alembic
from pyrig.core.resources import resource_content
from reflex.utils.migrations import TEMPLATE_ENV_PY

from pyrig_webapp_db.rig import resources
from pyrig_webapp_db.rig.configs.migrations import (
    DatabaseMigratorConfigFile,
    MakeMigrationsShellConfigFile,
    MigrationEnvironmentConfigFile,
    MigrationRevisionsInitConfigFile,
    MigrationRevisionTemplateConfigFile,
    MigrationsInitConfigFile,
)


class TestDatabaseMigratorConfigFile:
    """Test class."""

    def test_content(self) -> None:
        """Test method."""
        assert DatabaseMigratorConfigFile.I.content() == (
            "[alembic]\nscript_location = %(here)s/migrations\n"
        )

    def test_extension(self) -> None:
        """Test method."""
        assert DatabaseMigratorConfigFile.I.extension() == "ini"

    def test_parent_path(self) -> None:
        """Test method."""
        assert DatabaseMigratorConfigFile.I.parent_path() == Path()

    def test_stem(self) -> None:
        """Test method."""
        assert DatabaseMigratorConfigFile.I.stem() == "alembic"


class TestMakeMigrationsShellConfigFile:
    """Test class."""

    def test_script(self) -> None:
        """Test method."""
        assert (
            MakeMigrationsShellConfigFile.I.script()
            == """message="${1}"

export REFLEX_DB_URL="sqlite:///migrations.db"

uv run reflex db migrate
uv run reflex db makemigrations --message "${message}"
uv run reflex db migrate
"""
        )

    def test_stem(self) -> None:
        """Test method."""
        assert MakeMigrationsShellConfigFile.I.stem() == "make-migrations"


class TestMigrationEnvironmentConfigFile:
    """Test class."""

    def test_content(self) -> None:
        """Test method."""
        assert MigrationEnvironmentConfigFile.I.content() == resource_content(
            "migration_env",
            resources,
        )

    def test_content_is_up_to_date(self) -> None:
        """Check that similarity to Reflex's template has not changed.

        Update the baseline after reviewing intentional changes.
        """
        local = MigrationEnvironmentConfigFile.I.content().splitlines()
        upstream = TEMPLATE_ENV_PY.read_text(encoding="utf-8").splitlines()
        similarity = SequenceMatcher(None, local, upstream, autojunk=False).ratio()
        similarity = round(similarity, 4)
        baseline = 0.5268
        assert similarity == baseline, f"""Migration environment similarity changed.
The similarity between the local and upstream templates changed
from {baseline} to {similarity}.
Review Reflex's template changes."""

    def test_parent_path(self) -> None:
        """Test method."""
        assert MigrationEnvironmentConfigFile.I.parent_path() == Path("migrations")

    def test_stem(self) -> None:
        """Test method."""
        assert MigrationEnvironmentConfigFile.I.stem() == "env"


class TestMigrationRevisionTemplateConfigFile:
    """Test class."""

    def test_content(self) -> None:
        """Test method."""
        assert MigrationRevisionTemplateConfigFile.I.content() == resource_content(
            "templates/generic/script.py.mako",
            alembic,
        )

    def test_extension(self) -> None:
        """Test method."""
        assert MigrationRevisionTemplateConfigFile.I.extension() == "mako"

    def test_parent_path(self) -> None:
        """Test method."""
        assert MigrationRevisionTemplateConfigFile.I.parent_path() == Path("migrations")

    def test_stem(self) -> None:
        """Test method."""
        assert MigrationRevisionTemplateConfigFile.I.stem() == "script.py"


class TestMigrationRevisionsInitConfigFile:
    """Test class."""

    def test_content(self) -> None:
        """Test method."""
        assert MigrationRevisionsInitConfigFile.I.content() == (
            '"""Migration revisions."""\n'
        )

    def test_parent_path(self) -> None:
        """Test method."""
        assert MigrationRevisionsInitConfigFile.I.parent_path() == Path(
            "migrations/versions",
        )


class TestMigrationsInitConfigFile:
    """Test class."""

    def test_content(self) -> None:
        """Test method."""
        assert MigrationsInitConfigFile.I.content() == '"""Database migrations."""\n'

    def test_parent_path(self) -> None:
        """Test method."""
        assert MigrationsInitConfigFile.I.parent_path() == Path("migrations")
