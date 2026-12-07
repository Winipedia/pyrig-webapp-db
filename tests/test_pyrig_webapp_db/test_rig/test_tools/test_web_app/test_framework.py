"""Test module."""

from pyrig_webapp_db.rig.tools.web_app.framework import WebAppFramework


class TestWebAppFramework:
    """Test class."""

    def test_database_args(self) -> None:
        """Test method."""
        raise NotImplementedError

    def test_database_migrate_args(self) -> None:
        """Test method."""
        raise NotImplementedError

    def test_env_var_async_db_url(self) -> None:
        """Test method."""
        assert WebAppFramework.I.env_var_async_db_url() == "REFLEX_ASYNC_DB_URL"

    def test_env_var_db_url(self) -> None:
        """Test method."""
        assert WebAppFramework.I.env_var_db_url() == "REFLEX_DB_URL"

    def test_runtime_dependencies(self) -> None:
        """Test method."""
        assert "sqlalchemy-abstractions" in WebAppFramework.I.runtime_dependencies()
