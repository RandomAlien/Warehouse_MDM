"""Unmerge — reverse a bad merge and keep it reversed.

Mechanism (non-destructive): deactivate the relevant map_<entity> rows
(is_active=false, deactivated_at, deactivated_reason) AND write a never_match row to
exceptions_<entity>. On the next run, matching honors the exception so the records
stay separated (requirements §3.4, §8.4).
"""

from __future__ import annotations

from whmdm.backends.base import Backend


def unmerge(
    backend: Backend,
    entity: str,
    record_a: str,
    record_b: str,
    reason: str,
    created_by: str,
) -> None:
    """Deactivate mappings between two records and record a never_match exception."""
    raise NotImplementedError("Phase 5")
