"""whmdm command-line interface.

Commands (see requirements §4):
    whmdm init      Scaffold a config file + load the demo dataset.
    whmdm run       Run the full pipeline: standardize -> block -> match -> survive -> publish.
    whmdm unmerge   Reverse a bad merge and record a never_match exception.
"""

from pathlib import Path

import click

from whmdm import __version__


@click.group()
@click.version_option(__version__, prog_name="whmdm")
def main() -> None:
    """Warehouse-native Master Data Management."""


@main.command()
@click.option("--config", "config_path", default="whmdm.yml",
              help="Where to write the scaffolded project config.")
@click.option("--force", is_flag=True, help="Overwrite the config if it already exists.")
def init(config_path: str, force: bool) -> None:
    """Scaffold a starter project config (the whole MDM data model in one YAML)."""
    from whmdm.scaffold import scaffold_project

    try:
        created = scaffold_project(Path(config_path), force=force)
    except FileExistsError as exc:
        raise click.ClickException(str(exc)) from exc

    click.echo("Scaffolded:")
    for path in created:
        click.echo(f"  {path}")

    click.echo(
        f"\nNext: edit {config_path} - define your entities and point each source at"
        f"\n      its warehouse table - then run:"
        f"\n  whmdm run --config {config_path}"
    )


@main.command()
@click.option("--config", "config_path", required=True, help="Path to the pipeline YAML config.")
def run(config_path: str) -> None:
    """Run the full MDM pipeline."""
    raise NotImplementedError("Phase 3-4: run standardize -> match -> survive -> publish")


@main.command()
@click.option("--config", "config_path", required=True, help="Path to the pipeline YAML config.")
@click.option("--record-a", required=True, help="Source record id (system:id).")
@click.option("--record-b", required=True, help="Source record id (system:id).")
@click.option("--reason", default="manual unmerge", help="Audit reason for the unmerge.")
def unmerge(config_path: str, record_a: str, record_b: str, reason: str) -> None:
    """Mark a mapping inactive and write a never_match exception."""
    raise NotImplementedError("Phase 5: deactivate mapping + write exception, then rerun")


if __name__ == "__main__":
    main()
