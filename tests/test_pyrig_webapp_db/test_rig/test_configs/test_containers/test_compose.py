"""Test module."""

from pyrig_webapp_db.rig.configs.containers.compose import ComposeConfigFile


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

    def test_services(self) -> None:
        """Test method."""
        assert (
            ComposeConfigFile.I.services()[-1] == ComposeConfigFile.I.service_database
        )

    def test_volume_name_database_data(self) -> None:
        """Test method."""
        assert ComposeConfigFile.I.volume_name_database_data() == "database-data"
