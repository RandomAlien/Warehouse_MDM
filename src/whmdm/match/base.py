"""Matcher interface — isolates the matching engine so engines are swappable.

Splink is the v1 implementation; deterministic SQL is another. Pinning to this
interface protects the rest of the pipeline from upstream API changes (requirements §10).
"""

from __future__ import annotations

from abc import ABC, abstractmethod

from whmdm.backends.base import Backend


class Matcher(ABC):
    @abstractmethod
    def match(self, backend: Backend, standardized_table: str) -> str:
        """Run matching against the standardized table.

        Returns the name of a warehouse table of candidate pairs/clusters with a
        match_rule_id and match_score per edge. All work happens in-warehouse.
        """
