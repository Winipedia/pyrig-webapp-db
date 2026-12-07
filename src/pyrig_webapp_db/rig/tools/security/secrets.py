"""Secrets scanner configuration for database migrations."""

import re
from typing import Any, override

from pyrig.core.subprocesses import Args
from pyrig.rig.tools.security.secrets import SecretsChecker as BaseSecretsChecker

from pyrig_webapp_db.rig.tools.database import Database


class SecretsChecker(BaseSecretsChecker):
    """Customize the secrets scanner for migration revision files."""

    @override
    def check_hook(self) -> dict[str, Any]:
        """Return the secrets hook with migration revision files excluded."""
        hook = super().check_hook()
        path = re.escape(Database.I.migrations_dir().as_posix())
        hook.setdefault("args", []).extend(
            Args(f"--exclude-files=^{path}/"),
        )
        return hook
