"""Name standardization: trim, case-fold, strip titles/suffixes, split parts."""

from __future__ import annotations


def clean_name_sql(column: str) -> str:
    """Return a SQL expression that standardizes a name column."""
    raise NotImplementedError("Phase 2")
