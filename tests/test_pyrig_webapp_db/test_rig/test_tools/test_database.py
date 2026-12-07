"""Test module."""

from pathlib import Path

from pyrig.core.subprocesses import Args
from pyrig.rig.tools.base.tool import Group

from pyrig_webapp_db.rig.tools.database import Database


class TestDatabase:
    """Test class."""

    def test_connection_url(self) -> None:
        """Test method."""
        assert Database.I.connection_url() == "postgresql+psycopg://"

    def test_container_image(self) -> None:
        """Test method."""
        assert Database.I.container_image() == "docker.io/library/postgres:latest"

    def test_data_directory(self) -> None:
        """Test method."""
        assert Database.I.data_directory() == Path("var/lib/postgresql")

    def test_default_user(self) -> None:
        """Test method."""
        assert Database.I.default_user() == "postgres"

    def test_dev_dependencies(self) -> None:
        """Test method."""
        assert Database.I.dev_dependencies() == ()

    def test_driver(self) -> None:
        """Test method."""
        assert Database.I.driver() == "psycopg"

    def test_env_var_client_host(self) -> None:
        """Test method."""
        assert Database.I.env_var_client_host() == "PGHOST"

    def test_env_var_client_password(self) -> None:
        """Test method."""
        assert Database.I.env_var_client_password() == "PGPASSWORD"

    def test_env_var_client_user(self) -> None:
        """Test method."""
        assert Database.I.env_var_client_user() == "PGUSER"

    def test_env_var_image_password(self) -> None:
        """Test method."""
        assert Database.I.env_var_image_password() == "POSTGRES_PASSWORD"

    def test_env_var_password(self) -> None:
        """Test method."""
        assert Database.I.env_var_password() == "DATABASE_PASSWORD"

    def test_group(self) -> None:
        """Test method."""
        assert Database.I.group() == Group.TOOLING

    def test_health_check_args(self) -> None:
        """Test method."""
        assert Database.I.health_check_args() == Args(
            "pg_isready",
            "--host=localhost",
            "--username=postgres",
        )

    def test_image_url(self) -> None:
        """Test method."""
        assert Database.I.image_url() == (
            "https://img.shields.io/badge/postgresql-336791?logo=postgresql&logoColor=white"
        )

    def test_link_url(self) -> None:
        """Test method."""
        assert Database.I.link_url() == "https://www.postgresql.org/docs/"

    def test_local_migration_url(self) -> None:
        """Test method."""
        assert Database.I.local_migration_url() == "sqlite:///migration-dev.db"

    def test_migrations_dir(self) -> None:
        """Test method."""
        assert Database.I.migrations_dir() == Path("migrations") / "versions"

    def test_migrator(self) -> None:
        """Test method."""
        assert Database.I.migrator() == "alembic"

    def test_migrator_dir(self) -> None:
        """Test method."""
        assert Database.I.migrator_dir() == Path("migrations")

    def test_name(self) -> None:
        """Test method."""
        assert Database.I.name() == "postgresql"

    def test_runtime_dependencies(self) -> None:
        """Test method."""
        assert Database.I.runtime_dependencies() == (
            "psycopg[binary]",
            "reflex[db]",
        )

    def test_server(self) -> None:
        """Test method."""
        assert Database.I.server() == "postgres"
