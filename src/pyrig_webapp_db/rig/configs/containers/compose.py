"""Compose configuration management."""

from pyrig_webapp.rig.configs.containers.compose import (
    ComposeConfigFile as BaseComposeConfigFile,
)


class ComposeConfigFile(BaseComposeConfigFile):
    """You can override methods from the base class to customize behavior."""
