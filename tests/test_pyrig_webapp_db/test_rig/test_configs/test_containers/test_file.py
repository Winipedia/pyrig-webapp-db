"""Test module."""

from pathlib import Path

from pyrig_containers.rig.configs.containers.file import ContainerfileConfigFile


class TestContainerfileConfigFile:
    """Test class."""

    def test_required_dirs(self) -> None:
        """Test method."""
        assert Path("migrations") in ContainerfileConfigFile.I.required_dirs()

    def test_required_files(self) -> None:
        """Test method."""
        assert Path("alembic.ini") in ContainerfileConfigFile.I.required_files()
