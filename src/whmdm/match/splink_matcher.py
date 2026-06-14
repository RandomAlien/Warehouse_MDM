"""Splink-backed probabilistic matcher (embedded matching engine).

Splink runs its computation in the same warehouse backend (DuckDB/Snowflake), so no
full datasets are pulled into Python. Pin the Splink version (requirements §10).
"""

from __future__ import annotations

from whmdm.backends.base import Backend
from whmdm.match.base import Matcher


class SplinkMatcher(Matcher):
    def __init__(self, splink_settings: dict) -> None:
        self.settings = splink_settings

    def match(self, backend: Backend, standardized_table: str) -> str:
        raise NotImplementedError("Phase 3")
