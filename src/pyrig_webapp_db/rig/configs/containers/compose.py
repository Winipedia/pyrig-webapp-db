"""Container compose configuration management."""

from collections.abc import Callable
from pathlib import Path
from typing import Any, override

from pyrig_webapp.rig.configs.containers.compose import (
    ComposeConfigFile as BaseComposeConfigFile,
)

from pyrig_webapp_db.rig.tools.database import Database
from pyrig_webapp_db.rig.tools.web_app.framework import WebAppFramework


class ComposeConfigFile(BaseComposeConfigFile):
    """Configure the web app and its persistent database."""

    @override
    def named_volumes(self) -> dict[str, Any]:
        """Return named volumes for the web app and database."""
        return {
            **super().named_volumes(),
            self.volume_name_database_data(): {},
        }

    @override
    def service_app_depends_on(self) -> dict[str, Any]:
        """Wait for the database to become healthy before starting the app."""
        return self.depends_on(service=self.service_database)

    @override
    def service_app_environment(self) -> dict[str, Any]:
        """Return environment variables for the web app database connection."""
        return {
            **super().service_app_environment(),
            WebAppFramework.I.env_var_db_url(): Database.I.connection_url(),
            WebAppFramework.I.env_var_async_db_url(): Database.I.connection_url(),
            Database.I.env_var_client_host(): self.service_database_name(),
            Database.I.env_var_client_user(): Database.I.default_user(),
            Database.I.env_var_client_password(): (
                f"${{{Database.I.env_var_password()}:?}}"
            ),
        }

    @override
    def services(self) -> tuple[Callable[[], dict[str, Any]], ...]:
        """Return service factories for the composed application."""
        return (*super().services(), self.service_database)

    def service_database_name(self) -> str:
        """Return the database container service name."""
        return self.service_name(self.service_database)

    def service_database(self) -> dict[str, Any]:
        """Build the database container service configuration."""
        return self.service(**self.service_database_settings())

    def service_database_settings(self) -> dict[str, Any]:
        """Return settings for the database container service."""
        return {
            "image": self.service_database_image(),
            "pull_policy": self.service_database_pull_policy(),
            "environment": self.service_database_environment(),
            "volumes": self.service_database_volumes(),
            "depends_on": self.service_database_depends_on(),
            "health_check": self.service_database_health_check(),
            "cap_add": self.service_database_cap_add(),
        }

    def service_database_cap_add(self) -> list[str]:
        """Return capabilities required by the database container."""
        return ["CHOWN", "DAC_OVERRIDE", "SETGID", "SETUID"]

    def service_database_depends_on(self) -> dict[str, Any]:
        """Return the database container service dependencies."""
        return {}

    def service_database_environment(self) -> dict[str, Any]:
        """Return environment variables for the database container."""
        password = Database.I.env_var_password()
        return {Database.I.env_var_image_password(): f"${{{password}:?}}"}

    def service_database_health_check(self) -> dict[str, Any]:
        """Return the database container health check."""
        return self.health_check(
            test=("CMD", *Database.I.health_check_args()),
            start_period="30s",
            start_interval="1s",
        )

    def service_database_image(self) -> str:
        """Return the database container image."""
        return Database.I.container_image()

    def service_database_pull_policy(self) -> str:
        """Return the database image pull policy."""
        return "always"

    def service_database_volumes(self) -> list[dict[str, Any]]:
        """Return persistent volume mounts for the database."""
        return [
            self.volume(
                Path(self.volume_name_database_data()),
                Database.I.data_directory(),
            ),
        ]

    def volume_name_database_data(self) -> str:
        """Return the name of the persistent database volume."""
        return "database-data"
