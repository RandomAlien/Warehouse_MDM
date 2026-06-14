"""Materialize the four output tables/views (requirements §4).

    golden_<entity>      derived golden records (rebuilt every run)
    map_<entity>         source -> golden mapping + merge metadata + is_active
    exceptions_<entity>  never_match / always_match overrides
    hist_<entity>        SCD2 history of the golden record

Golden records are always derivable from sources + map + exceptions; deleting and
rebuilding must produce identical results (idempotency, requirements §5, §8.3).
"""

from __future__ import annotations

from whmdm.backends.base import Backend


def publish_outputs(backend: Backend, entity: str) -> None:
    """Materialize golden_/map_/exceptions_/hist_ tables for the entity."""
    raise NotImplementedError("Phase 4-5")
