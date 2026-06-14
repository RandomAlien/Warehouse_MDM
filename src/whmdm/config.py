"""Project configuration: the single YAML file that defines the whole MDM model.

Reltio-L3-inspired but in YAML. One file declares the source systems and a list of
entity types; each entity declares its attribute model, how raw source tables map
into those attributes, its match rules, and its survivorship rules.

See src/whmdm/templates/config.yml for the canonical shape (HCP + HCO examples).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml


@dataclass
class AttributeConfig:
    """One attribute in an entity's model. Nested attributes recurse via `attributes`."""
    name: str
    type: str = "String"                  # String | Integer | Date | Boolean | Nested
    identifier: bool = False              # strong, high-trust match key (NPI, DEA, ...)
    max: str = "one"                      # "one" | "many" (repeating / nested group)
    attributes: list["AttributeConfig"] = field(default_factory=list)  # for type: Nested


@dataclass
class SourceMapping:
    """Maps one raw source table into an entity's attributes."""
    source: str                           # references a declared source system
    table: str                            # fully-qualified raw table (database.schema.table)
    record_id: str                        # column holding the source record id
    updated_at: str | None = None         # column driving "most_recent" survivorship
    map: dict[str, str] = field(default_factory=dict)  # attribute(.path) -> source column


@dataclass
class MatchRule:
    """A Reltio-style match rule. ANDs its comparators; scope governs auto vs review."""
    name: str
    scope: str                            # "automatic" (auto-merge) | "suspect" (review)
    comparators: list[dict[str, Any]] = field(default_factory=list)  # {attribute, method}


@dataclass
class EntityConfig:
    name: str
    label: str | None = None
    description: str | None = None
    attributes: list[AttributeConfig] = field(default_factory=list)
    source_mappings: list[SourceMapping] = field(default_factory=list)
    match: list[MatchRule] = field(default_factory=list)
    survivorship: list[dict[str, Any]] = field(default_factory=list)  # {attribute, rule, ...}


@dataclass
class SourceSystem:
    name: str
    label: str | None = None


@dataclass
class ProjectConfig:
    """The whole project: connection + source systems + entity model."""
    name: str
    backend: str                          # "duckdb" | "snowflake"
    version: int = 1
    connection: dict[str, Any] = field(default_factory=dict)
    sources: list[SourceSystem] = field(default_factory=list)
    entities: list[EntityConfig] = field(default_factory=list)

    @classmethod
    def from_yaml(cls, path: str | Path) -> "ProjectConfig":
        """Load and validate a project config from a YAML file."""
        raise NotImplementedError("Phase 1: parse + validate YAML into ProjectConfig")


def load_config(path: str | Path) -> ProjectConfig:
    return ProjectConfig.from_yaml(path)
