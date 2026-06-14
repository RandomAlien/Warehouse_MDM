"""Email standardization: lowercase, trim, validate shape, normalize domain."""

from __future__ import annotations


def clean_email_sql(column: str) -> str:
    """Return a SQL expression that standardizes an email column."""
    raise NotImplementedError("Phase 2")
