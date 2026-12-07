"""Test module."""

from pyrig_webapp_db.rig.configs.containers.compose import (
    ComposeBuildConfigFile,
    ComposeConfigFile,
    ComposePullConfigFile,
)


class TestComposeAppOverrideConfigFile:
    """Test class."""

    def test__configs(self) -> None:
        """Test method."""
        raise NotImplementedError

    def test_service_migration_settings(self) -> None:
        """Test method."""
        raise NotImplementedError


class TestComposeBuildConfigFile:
    """Test class."""

    def test_service_migration_settings(self) -> None:
        """Test method."""
        assert ComposeBuildConfigFile.I.service_migration_settings() == {
            "build": {},
        }


class TestComposeConfigFile:
    """Test class."""

    def test_named_volumes(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.named_volumes() == {
            "web-server-data": {},
            "database-data": {},
        }

    def test_service_app_depends_on(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_app_depends_on() == {
            "database": {"condition": "service_healthy"},
            "migration": {"condition": "service_completed_successfully"},
        }

    def test_service_app_environment(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_app_environment() == {
            "REFLEX_DB_URL": "postgresql+psycopg://",
            "REFLEX_ASYNC_DB_URL": "postgresql+psycopg://",
            "PGHOST": "database",
            "PGUSER": "postgres",
            "PGPASSWORD": "${DATABASE_PASSWORD:?}",
        }

    def test_service_database(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_database() == {
            "image": "docker.io/library/postgres:latest",
            "pull_policy": "always",
            "environment": {"POSTGRES_PASSWORD": "${DATABASE_PASSWORD:?}"},
            "volumes": [
                {
                    "type": "volume",
                    "source": "database-data",
                    "target": "/var/lib/postgresql",
                },
            ],
            "restart": "always",
            "healthcheck": {
                "test": [
                    "CMD",
                    "pg_isready",
                    "--host=localhost",
                    "--username=postgres",
                ],
                "start_period": "30s",
                "start_interval": "1s",
            },
            "cap_drop": ["ALL"],
            "cap_add": ["CHOWN", "DAC_OVERRIDE", "SETGID", "SETUID"],
            "security_opt": ["no-new-privileges:true"],
        }

    def test_service_database_cap_add(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_database_cap_add() == [
            "CHOWN",
            "DAC_OVERRIDE",
            "SETGID",
            "SETUID",
        ]

    def test_service_database_depends_on(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_database_depends_on() == {}

    def test_service_database_environment(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_database_environment() == {
            "POSTGRES_PASSWORD": "${DATABASE_PASSWORD:?}",
        }

    def test_service_database_health_check(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_database_health_check() == {
            "test": [
                "CMD",
                "pg_isready",
                "--host=localhost",
                "--username=postgres",
            ],
            "start_period": "30s",
            "start_interval": "1s",
        }

    def test_service_database_image(self) -> None:
        """Test method."""
        assert (
            ComposeConfigFile.I.service_database_image()
            == "docker.io/library/postgres:latest"
        )

    def test_service_database_name(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_database_name() == "database"

    def test_service_database_ports(self) -> None:
        """Test method."""
        raise NotImplementedError

    def test_service_database_pull_policy(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_database_pull_policy() == "always"

    def test_service_database_settings(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_database_settings() == {
            "image": "docker.io/library/postgres:latest",
            "pull_policy": "always",
            "environment": {"POSTGRES_PASSWORD": "${DATABASE_PASSWORD:?}"},
            "volumes": [
                {
                    "type": "volume",
                    "source": "database-data",
                    "target": "/var/lib/postgresql",
                },
            ],
            "depends_on": {},
            "health_check": {
                "test": [
                    "CMD",
                    "pg_isready",
                    "--host=localhost",
                    "--username=postgres",
                ],
                "start_period": "30s",
                "start_interval": "1s",
            },
            "cap_add": ["CHOWN", "DAC_OVERRIDE", "SETGID", "SETUID"],
            "ports": [],
        }

    def test_service_database_volumes(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_database_volumes() == [
            {
                "type": "volume",
                "source": "database-data",
                "target": "/var/lib/postgresql",
            },
        ]

    def test_service_migration(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_migration() == {
            "command": ["db", "migrate"],
            "environment": {
                "PGHOST": "database",
                "PGPASSWORD": "${DATABASE_PASSWORD:?}",
                "PGUSER": "postgres",
                "REFLEX_ASYNC_DB_URL": "postgresql+psycopg://",
                "REFLEX_DB_URL": "postgresql+psycopg://",
            },
            "depends_on": {
                "database": {"condition": "service_healthy"},
            },
            "restart": "no",
            "cap_drop": ["ALL"],
            "security_opt": ["no-new-privileges:true"],
        }

    def test_service_migration_cap_add(self) -> None:
        """Test method."""
        raise NotImplementedError

    def test_service_migration_command(self) -> None:
        """Test method."""
        raise NotImplementedError

    def test_service_migration_depends_on(self) -> None:
        """Test method."""
        raise NotImplementedError

    def test_service_migration_environment(self) -> None:
        """Test method."""
        raise NotImplementedError

    def test_service_migration_health_check(self) -> None:
        """Test method."""
        raise NotImplementedError

    def test_service_migration_name(self) -> None:
        """Test method."""
        raise NotImplementedError

    def test_service_migration_ports(self) -> None:
        """Test method."""
        raise NotImplementedError

    def test_service_migration_restart(self) -> None:
        """Test method."""
        raise NotImplementedError

    def test_service_migration_settings(self) -> None:
        """Test method."""
        raise NotImplementedError

    def test_service_migration_volumes(self) -> None:
        """Test method."""
        raise NotImplementedError

    def test_services(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.service_database in ComposeConfigFile.I.services()
        assert ComposeConfigFile.I.service_migration in ComposeConfigFile.I.services()

    def test_volume_name_database_data(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.volume_name_database_data() == "database-data"


class TestComposePullConfigFile:
    """Test class."""

    def test_service_migration_settings(self) -> None:
        """Test method."""
        assert ComposePullConfigFile.I.service_migration_settings() == {
            "image": "ghcr.io/winipedia/pyrig-webapp-db:latest",
            "pull_policy": "always",
        }
