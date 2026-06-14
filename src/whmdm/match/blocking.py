"""Blocking — generate candidate-pair SQL from declarative blocking rules.

Blocking cuts the O(n^2) comparison space before matching runs.
"""

from __future__ import annotations


def blocking_sql(standardized_table: str, blocking_rules: list[str]) -> str:
    """Return SQL producing candidate record pairs from the blocking rules."""
    raise NotImplementedError("Phase 3")
