"""Deterministic matching — exact/rule-based matches expressed in native SQL.

Runs before probabilistic matching for high-confidence links (e.g. identical email).
"""

from __future__ import annotations

from whmdm.backends.base import Backend
from whmdm.match.base import Matcher


class DeterministicMatcher(Matcher):
    def __init__(self, rules: list[dict]) -> None:
        self.rules = rules

    def match(self, backend: Backend, standardized_table: str) -> str:
        raise NotImplementedError("Phase 3")
