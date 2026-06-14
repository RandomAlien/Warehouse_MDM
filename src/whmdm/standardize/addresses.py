"""Address standardization: expand abbreviations, normalize casing, split components."""

from __future__ import annotations


def clean_address_sql(column: str) -> str:
    """Return a SQL expression that standardizes an address column."""
    raise NotImplementedError("Phase 2")
