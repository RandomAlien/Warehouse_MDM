"""Phone standardization: strip formatting, normalize to E.164-ish digits."""

from __future__ import annotations


def clean_phone_sql(column: str, default_region: str = "US") -> str:
    """Return a SQL expression that standardizes a phone column."""
    raise NotImplementedError("Phase 2")
