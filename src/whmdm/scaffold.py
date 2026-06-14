"""Project scaffolding for `whmdm init`.

Copies bundled template files (a starter config + demo dataset) out into the user's
project so they have a runnable pipeline immediately. The templates live under
``src/whmdm/templates/`` and are shipped with the package.
"""

from __future__ import annotations

from importlib import resources
from pathlib import Path

# Where the demo dataset is written, relative to the current working directory.
DEMO_DIR = Path("data/demo")
DEMO_FILES = ("crm_customers.csv", "billing_customers.csv")


def _read_template(*parts: str) -> str:
    """Read a packaged template file as text (e.g. _read_template("demo", "x.csv"))."""
    resource = resources.files("whmdm").joinpath("templates", *parts)
    return resource.read_text(encoding="utf-8")


def _write(dest: Path, content: str, *, force: bool, created: list[Path]) -> None:
    """Write content to dest unless it already exists (respecting --force)."""
    if dest.exists() and not force:
        return
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(content, encoding="utf-8")
    created.append(dest)


def scaffold_project(config_path: Path, *, force: bool = False) -> list[Path]:
    """Scaffold a starter config and the demo dataset.

    Returns the list of paths actually written. Existing files are skipped unless
    ``force`` is set; the config is the exception — overwriting it without ``force``
    raises, because it is the file the user is most likely to have edited.
    """
    if config_path.exists() and not force:
        raise FileExistsError(
            f"{config_path} already exists. Pass --force to overwrite, "
            f"or choose another path with --config."
        )

    created: list[Path] = []
    _write(config_path, _read_template("config.customer.yml"), force=True, created=created)

    for filename in DEMO_FILES:
        _write(DEMO_DIR / filename, _read_template("demo", filename),
               force=force, created=created)

    return created
