"""DuckDB backend — v1 free, local, zero-setup path for the quickstart."""

from __future__ import annotations

from typing import Any

from whmdm.backends.base import Backend


class DuckDBBackend(Backend):
    def __init__(self, database: str = "whmdm.duckdb") -> None:
        self.database = database
        self._conn = None  # lazily opened duckdb connection

    def execute(self, sql: str, params: dict[str, Any] | None = None) -> None:
        raise NotImplementedError("Phase 1")

    def fetch_scalar(self, sql: str) -> Any:
        raise NotImplementedError("Phase 1")

    def materialize(self, name: str, select_sql: str, as_view: bool = False) -> None:
        raise NotImplementedError("Phase 1")

    def close(self) -> None:
        raise NotImplementedError("Phase 1")
