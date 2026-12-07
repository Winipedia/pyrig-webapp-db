"""Explicit references for reviewed dead code false positives."""

from pyrig.rig.configs.base.config_file import ConfigFile
from pyrig.rig.configs.base.shell import ShellConfigFile
from pyrig.rig.configs.base.string_ import StringConfigFile
from pyrig.rig.tools.base.tool import Tool
from pyrig_webapp.rig.configs.containers.compose import ComposeConfigFile

from pyrig_webapp_db.rig.configs.migrations import (
    DatabaseMigratorConfigFile,
    MakeMigrationsShellConfigFile,
    MigrationEnvironmentConfigFile,
    MigrationRevisionsInitConfigFile,
    MigrationRevisionTemplateConfigFile,
    MigrationsInitConfigFile,
)
from pyrig_webapp_db.rig.configs.models_init import ModelsInitConfigFile

_CONFIG_FILE_OVERRIDES = (
    ComposeConfigFile.service_app_depends_on,
    ConfigFile.extension,
    ConfigFile.parent_path,
    ConfigFile.stem,
    ModelsInitConfigFile.copy_module,
    ShellConfigFile.script,
    StringConfigFile.content,
)
_CONFIG_FILES = (
    DatabaseMigratorConfigFile,
    MakeMigrationsShellConfigFile,
    MigrationEnvironmentConfigFile,
    MigrationsInitConfigFile,
    MigrationRevisionTemplateConfigFile,
    MigrationRevisionsInitConfigFile,
    ModelsInitConfigFile,
)
_TOOL_OVERRIDES = (
    Tool.dev_dependencies,
    Tool.group,
    Tool.image_url,
    Tool.link_url,
)
