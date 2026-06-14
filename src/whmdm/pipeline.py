"""Pipeline orchestrator: standardize -> block -> match -> survive -> publish.

Orchestrates the phases by generating SQL and executing it against the backend.
Idempotency requirement: running twice produces identical golden tables (requirements §8.3).
"""

from __future__ import annotations

from whmdm.config import PipelineConfig


class Pipeline:
    def __init__(self, config: PipelineConfig) -> None:
        self.config = config

    def run(self) -> None:
        """Execute every phase in order against the configured backend."""
        self.standardize()
        self.block_and_match()
        self.survive()
        self.publish()

    def standardize(self) -> None:
        raise NotImplementedError("Phase 2")

    def block_and_match(self) -> None:
        raise NotImplementedError("Phase 3: writes map_<entity>")

    def survive(self) -> None:
        raise NotImplementedError("Phase 4: builds golden record from survivorship rules")

    def publish(self) -> None:
        raise NotImplementedError("Phase 4-5: materialize golden_/map_/exceptions_/hist_ tables")
