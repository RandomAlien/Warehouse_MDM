"""Snowflake backend — v1 cloud path. Requires the `snowflake` extra."""

from __future__ import annotations

from typing import Any

from whmdm.backends.base import Backend


class SnowflakeBackend(Backend):
    def __init__(self, connection: dict[str, Any]) -> None:
        self.connection = connection
        self._conn = None

    def execute(self, sql: str, params: dict[str, Any] | None = None) -> None:
        raise NotImplementedError("Backend parity after DuckDB")

    def fetch_scalar(self, sql: str) -> Any:
        raise NotImplementedError("Backend parity after DuckDB")

    def materialize(self, name: str, select_sql: str, as_view: bool = False) -> None:
        raise NotImplementedError("Backend parity after DuckDB")

    def close(self) -> None:
        raise NotImplementedError("Backend parity after DuckDB")
