"""Generate the project environment synchronization script."""

from typing import override

from pyrig_webapp.rig.configs.host.env import (
    EnvHostShellConfigFile as BaseEnvHostShellConfigFile,
)

from pyrig_webapp_db.rig.tools.database import Database


class EnvHostShellConfigFile(BaseEnvHostShellConfigFile):
    """Add database configuration to the script."""

    @override
    def required_env_vars(self) -> tuple[str, ...]:
        """Return environment variables required by the host script."""
        return (*super().required_env_vars(), Database.I.env_var_password())
