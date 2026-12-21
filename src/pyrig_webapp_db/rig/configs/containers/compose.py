"""Container compose configuration management."""

from abc import abstractmethod
from collections.abc import Callable
from pathlib import Path
from typing import Any, override

from pyrig_containers.rig.configs.containers.compose import (
    ComposeAppOverrideConfigFile as BaseComposeAppOverrideConfigFile,
)
from pyrig_containers.rig.configs.containers.compose import (
    ComposeBuildConfigFile as BaseComposeBuildConfigFile,
)
from pyrig_containers.rig.configs.containers.compose import (
    ComposePullConfigFile as BaseComposePullConfigFile,
)
from pyrig_containers.rig.configs.containers.file import ContainerfileConfigFile
from pyrig_webapp.rig.configs.containers.compose import (
    ComposeConfigFile as BaseComposeConfigFile,
)

from pyrig_webapp_db.rig.tools.database import Database
from pyrig_webapp_db.rig.tools.web_app.framework import WebAppFramework


class ComposeAppOverrideConfigFile(BaseComposeAppOverrideConfigFile):
    """Configure app and migration services for a Compose mode."""

    @abstractmethod
    def service_migration_settings(self) -> dict[str, Any]:
        """Return migration service settings for this mode."""

    @override
    def _configs(self) -> dict[str, Any]:
        """Add the migration service to the app service override."""
        configs = super()._configs()
        configs["services"][ComposeConfigFile.I.service_migration_name()] = (
            self.service_migration_settings()
        )
        return configs


class ComposeBuildConfigFile(BaseComposeBuildConfigFile, ComposeAppOverrideConfigFile):
    """Configure the migration service to use the app build image."""

    @override
    def service_migration_settings(self) -> dict[str, Any]:
        """Return the locally built app image settings."""
        return self.service_app_settings()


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
        """Wait for the database and migration job before starting the app."""
        return {
            **self.depends_on(service=self.service_database),
            **self.depends_on(
                service=self.service_migration,
                condition="service_completed_successfully",
            ),
        }

    @override
    def services(self) -> tuple[Callable[[], dict[str, Any]], ...]:
        """Return service factories for the composed application."""
        return (*super().services(), self.service_database, self.service_migration)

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

    def service_migration_name(self) -> str:
        """Return the migration service name."""
        return self.service_name(self.service_migration)

    def service_migration(self) -> dict[str, Any]:
        """Build the one-shot database migration service."""
        return self.service(**self.service_migration_settings())

    def service_migration_settings(self) -> dict[str, Any]:
        """Return settings for the one-shot database migration service."""
        return {
            "command": self.service_migration_command(),
            "environment": self.service_migration_environment(),
            "volumes": self.service_migration_volumes(),
            "tmpfs": self.service_migration_tmpfs(),
            "depends_on": self.service_migration_depends_on(),
            "health_check": self.service_migration_health_check(),
            "cap_add": self.service_migration_cap_add(),
            "ports": self.service_migration_ports(),
            "restart": self.service_migration_restart(),
            "cpus": self.service_migration_cpus(),
            "memory": self.service_migration_memory(),
        }

    def service_migration_cap_add(self) -> list[str]:
        """Return capabilities to add to the migration service."""
        return []

    def service_migration_command(self) -> list[str]:
        """Return the migration command."""
        return list(
            WebAppFramework.I.database_migrate_args()[
                len(ContainerfileConfigFile.I.entrypoint_args()) :
            ],
        )

    def service_migration_cpus(self) -> float:
        """Return the CPU limit for the migration service."""
        return 1

    def service_migration_depends_on(self) -> dict[str, Any]:
        """Return the migration service dependencies."""
        return self.depends_on(service=self.service_database)

    def service_migration_environment(self) -> dict[str, Any]:
        """Return the environment variables for the migration service."""
        return self.service_app_environment()

    def service_migration_health_check(self) -> dict[str, Any]:
        """Return the migration service health check."""
        return {}

    def service_migration_memory(self) -> str:
        """Return the memory limit for the migration service."""
        return "1G"

    def service_migration_ports(self) -> list[dict[str, Any]]:
        """Return port mappings for the migration service."""
        return []

    def service_migration_restart(self) -> str:
        """Return the migration service restart policy."""
        return "no"

    def service_migration_tmpfs(self) -> list[Path]:
        """Return temporary mounts needed to load the web app."""
        return self.service_app_tmpfs()

    def service_migration_volumes(self) -> list[dict[str, Any]]:
        """Return volume mounts for the migration service."""
        return []

    def service_database_name(self) -> str:
        """Return the database container service name."""
        return self.service_name(self.service_database)

    def service_database(self) -> dict[str, Any]:
        """Build the database container service configuration."""
        return self.service(**self.service_database_settings())

    def service_database_settings(self) -> dict[str, Any]:
        """Return settings for the database container service."""
        return {
            "image": Database.I.container_image(),
            "pull_policy": self.service_database_pull_policy(),
            "environment": self.service_database_environment(),
            "volumes": self.service_database_volumes(),
            "depends_on": self.service_database_depends_on(),
            "health_check": self.service_database_health_check(),
            "cap_add": self.service_database_cap_add(),
            "ports": self.service_database_ports(),
            "cpus": self.service_database_cpus(),
            "memory": self.service_database_memory(),
        }

    def service_database_cap_add(self) -> list[str]:
        """Return capabilities required by the database container."""
        return ["CHOWN", "DAC_OVERRIDE", "SETGID", "SETUID"]

    def service_database_cpus(self) -> float:
        """Return the CPU limit for the database container."""
        return 4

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

    def service_database_memory(self) -> str:
        """Return the memory limit for the database container."""
        return "16G"

    def service_database_ports(self) -> list[dict[str, Any]]:
        """Return port mappings for the database service."""
        return []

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


class ComposePullConfigFile(BaseComposePullConfigFile, ComposeAppOverrideConfigFile):
    """Configure the migration service to use the published app image."""

    @override
    def service_migration_settings(self) -> dict[str, Any]:
        """Return settings for the migration service image override."""
        return self.service_app_settings()
