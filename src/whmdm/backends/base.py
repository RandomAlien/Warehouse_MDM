"""Backend interface — the only place SQL is executed against a warehouse.

Keeping execution behind this interface enforces the hard rule: no full-table pulls
into Python memory (requirements §4, §8.6).
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any


class Backend(ABC):
    @abstractmethod
    def execute(self, sql: str, params: dict[str, Any] | None = None) -> None:
        """Run a statement (DDL/DML) in the warehouse. No rows returned."""

    @abstractmethod
    def fetch_scalar(self, sql: str) -> Any:
        """Run a query returning a single value (counts, checks). Small results only."""

    @abstractmethod
    def materialize(self, name: str, select_sql: str, as_view: bool = False) -> None:
        """CREATE OR REPLACE a table/view from a SELECT, in-warehouse."""

    @abstractmethod
    def close(self) -> None:
        ...
