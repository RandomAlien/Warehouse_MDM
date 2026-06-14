"""Pipeline configuration: the single YAML file that drives the whole pipeline.

One config defines sources, standardization rules, blocking, matching, survivorship,
and output. See configs/example_customer.yml for the canonical shape.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml


@dataclass
class SourceConfig:
    name: str           # source_system
    location: str       # path / table reference
    record_id: str      # column holding the source record id


@dataclass
class MatchConfig:
    deterministic_rules: list[dict[str, Any]] = field(default_factory=list)
    blocking_rules: list[str] = field(default_factory=list)
    splink: dict[str, Any] = field(default_factory=dict)


@dataclass
class PipelineConfig:
    entity: str                              # e.g. "customer"
    backend: str                             # "duckdb" | "snowflake"
    sources: list[SourceConfig] = field(default_factory=list)
    standardize: dict[str, Any] = field(default_factory=dict)
    match: MatchConfig = field(default_factory=MatchConfig)
    survivorship: list[dict[str, Any]] = field(default_factory=list)
    connection: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def from_yaml(cls, path: str | Path) -> "PipelineConfig":
        """Load and validate a pipeline config from a YAML file."""
        raise NotImplementedError("Phase 1: parse + validate YAML into PipelineConfig")


def load_config(path: str | Path) -> PipelineConfig:
    return PipelineConfig.from_yaml(path)
