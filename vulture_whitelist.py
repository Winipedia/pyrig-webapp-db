"""Explicit references for reviewed dead code false positives."""

from pyrig.rig.tools.base.tool import Tool

from pyrig_webapp_db.rig.configs.models_init import ModelsInitConfigFile

_CONFIG_FILE_OVERRIDES = (ModelsInitConfigFile.copy_module,)
_CONFIG_FILES = (ModelsInitConfigFile,)
_TOOL_OVERRIDES = (
    Tool.dev_dependencies,
    Tool.group,
    Tool.image_url,
    Tool.link_url,
)
