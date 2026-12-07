"""Web application framework integration for generated web applications."""

from typing import override

from pyrig.core.subprocesses import Args
from pyrig_webapp.rig.tools.web_app.framework import (
    WebAppFramework as BaseWebAppFramework,
)


class WebAppFramework(BaseWebAppFramework):
    """Web application framework CLI integration and project metadata."""

    @override
    def runtime_dependencies(self) -> tuple[str, ...]:
        """Add additional runtime dependencies."""
        return (*super().runtime_dependencies(), "sqlalchemy-abstractions")

    def database_migrate_args(self, *args: str) -> Args:
        """Return database migration command-line arguments.

        Args:
            *args: Additional arguments appended after ``migrate``.
        """
        return self.database_args("migrate", *args)

    def env_var_async_db_url(self) -> str:
        """Return the framework's asynchronous database URL variable name."""
        return "REFLEX_ASYNC_DB_URL"

    def env_var_db_url(self) -> str:
        """Return the framework's database URL variable name."""
        return "REFLEX_DB_URL"

    def database_args(self, *args: str) -> Args:
        """Return database operation command-line arguments.

        Args:
            *args: Database subcommand arguments.
        """
        return self.args("db", *args)
