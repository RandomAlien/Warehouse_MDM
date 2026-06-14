"""Matching layer (Phase 3).

Deterministic rules in native SQL + probabilistic matching via Splink, both behind
the `Matcher` interface so the engine is swappable (risk mitigation, requirements §10).
Produces clusters that the publish step turns into the map_<entity> table.
"""

from whmdm.match.base import Matcher

__all__ = ["Matcher"]
