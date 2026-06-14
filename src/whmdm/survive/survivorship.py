"""Survivorship engine — builds the golden record field-by-field from YAML rules.

Supported rule kinds (declarative, in config): "most_recent", "source_priority",
"most_complete". Each golden field is traceable to the source record + rule that
produced it (requirements §8.7). Changing a rule changes the outcome on rerun (§8.5).
"""

from __future__ import annotations

from whmdm.backends.base import Backend


def build_golden_sql(
    standardized_table: str,
    map_table: str,
    survivorship_rules: list[dict],
) -> str:
    """Return SQL that derives one golden record per golden_id from the rules."""
    raise NotImplementedError("Phase 4")


def survive(backend: Backend, standardized_table: str, map_table: str,
            survivorship_rules: list[dict]) -> str:
    raise NotImplementedError("Phase 4")
