"""Test module."""

from pathlib import Path

import pytest
import requests
from pyrig.core.resources import resource_content
from pyrig.core.subprocesses import Args
from pyrig.rig.tools.base.tool import Group

from pyrig_webapp_db.rig import resources
from pyrig_webapp_db.rig.tools.database import Database


class TestDatabase:
    """Test class."""

    def test_connection_url(self) -> None:
        """Test method."""
        assert Database.I.connection_url() == "postgresql+psycopg://"

    def test_container_image(self) -> None:
        """Test method."""
        assert Database.I.container_image() == (
            "database_container_image",
            resources,
        )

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
        assert Database.I.local_migration_url() == "sqlite:///migrations.db"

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

    def test_remote_container_image(
        self,
        *,
        on_linux_and_latest_python_version_or_not_in_ci: bool,
    ) -> None:
        """Check that the pinned PostgreSQL image is current."""
        if not on_linux_and_latest_python_version_or_not_in_ci:
            pytest.skip("Remote check runs once in the CI matrix")

        image, version, algorithm, digest = resource_content(
            *Database.I.container_image(),
        ).splitlines()
        response = requests.get(
            "https://www.postgresql.org/versions.json",
            timeout=(3, 10),
        )
        response.raise_for_status()
        current_release = next(
            release for release in response.json() if release["current"]
        )
        latest_version = f"{current_release['major']}.{current_release['latestMinor']}"
        assert version == latest_version, (
            f"Update PostgreSQL image version from {version} to {latest_version} "
            "and refresh its digest"
        )

        repository = image.removeprefix("docker.io/")
        response = requests.get(
            f"https://hub.docker.com/v2/repositories/{repository}/tags/{version}",
            timeout=(3, 10),
        )
        response.raise_for_status()
        latest_digest = response.json()["digest"]
        assert f"{algorithm}:{digest}" == latest_digest, (
            f"Update PostgreSQL image digest for version {version}"
        )

    def test_runtime_dependencies(self) -> None:
        """Test method."""
        assert Database.I.runtime_dependencies() == (
            "psycopg[binary]",
            "reflex[db]",
        )

    def test_server(self) -> None:
        """Test method."""
        assert Database.I.server() == "postgres"
