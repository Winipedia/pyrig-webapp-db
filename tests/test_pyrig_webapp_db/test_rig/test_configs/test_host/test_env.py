"""Test module."""

from pyrig_webapp_db.rig.configs.host.env import EnvHostShellConfigFile


class TestEnvHostShellConfigFile:
    """Test class."""

    def test_required_env_vars(self) -> None:
        """Test method."""
        assert EnvHostShellConfigFile.I.required_env_vars() == (
            "SITE_ADDRESS",
            "BIND_IP",
            "DATABASE_PASSWORD",
        )
