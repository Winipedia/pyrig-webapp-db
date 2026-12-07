"""Test module."""

import re

from pyrig.rig.tools.security.secrets import SecretsChecker as BaseSecretsChecker

from pyrig_webapp_db.rig.tools.security.secrets import SecretsChecker


class TestSecretsChecker:
    """Test class."""

    def test_check_hook(self) -> None:
        """Test method."""
        hook = SecretsChecker.I.check_hook()
        expected = BaseSecretsChecker().check_hook()
        expected.setdefault("args", []).append("--exclude-files=^migrations/versions/")
        assert hook == expected

        pattern = hook["args"][-1].removeprefix("--exclude-files=")
        assert re.search(pattern, "migrations/versions/revision.py")
        assert re.search(pattern, "migrations/versions/nested/revision.py")
        assert not re.search(pattern, "migrations/versions_extra/revision.py")
        assert not re.search(pattern, "other/migrations/versions/revision.py")
        assert not re.search(pattern, "migrations/env.py")
