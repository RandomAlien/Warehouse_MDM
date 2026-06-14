"""Warehouse backends. v1: DuckDB + Snowflake."""

from whmdm.backends.base import Backend


def get_backend(name: str, connection: dict) -> Backend:
    """Factory: return a Backend implementation by name."""
    raise NotImplementedError("Phase 1/3: dispatch to duckdb/snowflake backend")
