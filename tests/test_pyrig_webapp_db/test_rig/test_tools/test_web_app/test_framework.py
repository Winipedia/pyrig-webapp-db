"""Test module."""

from pyrig.core.subprocesses import Args

from pyrig_webapp_db.rig.tools.web_app.framework import WebAppFramework


class TestWebAppFramework:
    """Test class."""

    def test_database_args(self) -> None:
        """Test method."""
        assert WebAppFramework.I.database_args("status") == Args(
            "reflex",
            "db",
            "status",
        )

    def test_database_make_migrations_args(self) -> None:
        """Test method."""
        assert WebAppFramework.I.database_make_migrations_args() == Args(
            "reflex",
            "db",
            "makemigrations",
        )
        assert WebAppFramework.I.database_make_migrations_args(
            "--extra",
            message="Add example",
        ) == Args(
            "reflex",
            "db",
            "makemigrations",
            "--message",
            "Add example",
            "--extra",
        )
        assert WebAppFramework.I.database_make_migrations_args(message="") == Args(
            "reflex",
            "db",
            "makemigrations",
            "--message",
            "",
        )

    def test_database_migrate_args(self) -> None:
        """Test method."""
        assert WebAppFramework.I.database_migrate_args("--extra") == Args(
            "reflex",
            "db",
            "migrate",
            "--extra",
        )

    def test_env_var_async_db_url(self) -> None:
        """Test method."""
        assert WebAppFramework.I.env_var_async_db_url() == "REFLEX_ASYNC_DB_URL"

    def test_env_var_db_url(self) -> None:
        """Test method."""
        assert WebAppFramework.I.env_var_db_url() == "REFLEX_DB_URL"

    def test_runtime_dependencies(self) -> None:
        """Test method."""
        assert "sqlalchemy-abstractions" in WebAppFramework.I.runtime_dependencies()
