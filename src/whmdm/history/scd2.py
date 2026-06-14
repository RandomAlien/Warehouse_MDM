"""SCD Type 2 history of the golden record and mapping table.

hist_<entity>(valid_from, valid_to, is_current, ...). On each run, close changed
current rows and open new versions so the audit trail shows what changed, when, and
by which rule (requirements §5).
"""

from __future__ import annotations

from whmdm.backends.base import Backend


def snapshot_scd2(backend: Backend, golden_table: str, hist_table: str) -> None:
    """Merge the current golden table into its SCD2 history table."""
    raise NotImplementedError("Phase 5")
