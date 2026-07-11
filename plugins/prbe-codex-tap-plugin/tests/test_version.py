import json
import tomllib
from pathlib import Path

import tap


def test_release_versions_stay_aligned() -> None:
    plugin_root = Path(__file__).parents[1]
    manifest = json.loads((plugin_root / ".codex-plugin" / "plugin.json").read_text())
    project = tomllib.loads((plugin_root / "pyproject.toml").read_text())["project"]
    lock_version = tomllib.loads((plugin_root / "uv.lock").read_text())["package"]
    package = next(item for item in lock_version if item["name"] == project["name"])

    assert manifest["version"] == project["version"] == package["version"] == tap.__version__
