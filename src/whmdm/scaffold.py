"""Project scaffolding for `whmdm init`.

Writes a single starter project config into the user's workspace. whmdm is
warehouse-native and dbt-style: the config is the whole MDM data model (entity
types, attributes, match rules, survivorship), Reltio-L3-inspired but in YAML.
It points at the RAW source tables already in the user's warehouse — no data is
copied or seeded.

The config template lives at ``src/whmdm/templates/config.yml`` and ships with the
package.
"""

from __future__ import annotations

from importlib import resources
from pathlib import Path

TEMPLATE = "config.yml"


def _read_template(name: str) -> str:
    """Read a packaged template file as text."""
    return resources.files("whmdm").joinpath("templates", name).read_text(encoding="utf-8")


def scaffold_project(config_path: Path, *, force: bool = False) -> list[Path]:
    """Write the starter project config to ``config_path``.

    Returns the list of paths written (one). Refuses to overwrite an existing config
    unless ``force`` is set — it is the file the user is most likely to have edited.
    """
    if config_path.exists() and not force:
        raise FileExistsError(
            f"{config_path} already exists. Pass --force to overwrite, "
            f"or --config to choose another path."
        )

    config_path.parent.mkdir(parents=True, exist_ok=True)
    config_path.write_text(_read_template(TEMPLATE), encoding="utf-8")
    return [config_path]
