"""Database integration for web applications."""

from pathlib import Path
from types import ModuleType
from typing import override

from pyrig.core.subprocesses import Args
from pyrig.rig.tools.base.tool import Group, Tool

from pyrig_webapp_db.rig import resources
from pyrig_webapp_db.rig.tools.web_app.framework import WebAppFramework


class Database(Tool):
    """Wrapper around database tooling and functionality."""

    @override
    def dev_dependencies(self) -> tuple[str, ...]:
        """Return no development dependencies for the containerized database."""
        return ()

    @override
    def group(self) -> str:
        """Return the tooling badge group."""
        return Group.TOOLING

    @override
    def image_url(self) -> str:
        """Return the database badge image URL."""
        return f"https://img.shields.io/badge/{self.shield_name()}-336791?logo={self.name()}&logoColor=white"

    @override
    def link_url(self) -> str:
        """Return the database documentation URL."""
        return "https://www.postgresql.org/docs/"

    @override
    def runtime_dependencies(self) -> tuple[str, ...]:
        """Return the database and web framework runtime dependencies."""
        return (
            *super().runtime_dependencies(),
            f"{self.driver()}[binary]",
            f"{WebAppFramework.I.name()}[db]",
        )

    @override
    def name(self) -> str:
        """Return the database tool name."""
        return "postgresql"

    def connection_url(self) -> str:
        """Return the database connection URL."""
        return f"{self.name()}+{self.driver()}://"

    def container_image(self) -> tuple[str, ModuleType]:
        """Return the pinned database image resource."""
        return ("database_container_image", resources)

    def data_directory(self) -> Path:
        """Return the database data directory inside the container."""
        return Path("var/lib/postgresql")

    def env_var_client_host(self) -> str:
        """Return the database client host variable name."""
        return "PGHOST"

    def env_var_client_password(self) -> str:
        """Return the database client password variable name."""
        return "PGPASSWORD"

    def env_var_client_user(self) -> str:
        """Return the database client user variable name."""
        return "PGUSER"

    def env_var_image_password(self) -> str:
        """Return the database image password variable name."""
        return "POSTGRES_PASSWORD"

    def env_var_password(self) -> str:
        """Return the project database password variable name."""
        return "DATABASE_PASSWORD"

    def health_check_args(self) -> Args:
        """Return arguments for the database readiness check."""
        return Args(
            "pg_isready",
            "--host=localhost",
            f"--username={self.default_user()}",
        )

    def local_migration_url(self) -> str:
        """Return the SQLite URL used to generate local migrations."""
        return "sqlite:///migrations.db"

    def migrations_dir(self) -> Path:
        """Return the database migration revisions directory."""
        return self.migrator_dir() / "versions"

    def migrator(self) -> str:
        """Return the database migrator tool name."""
        return "alembic"

    def default_user(self) -> str:
        """Return the database container's default superuser name."""
        return self.server()

    def driver(self) -> str:
        """Return the Python database driver package name."""
        return "psycopg"

    def migrator_dir(self) -> Path:
        """Return the database migration directory."""
        return Path("migrations")

    def server(self) -> str:
        """Return the database server executable name."""
        return "postgres"
