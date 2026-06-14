"""Pipeline orchestrator: standardize -> block -> match -> survive -> publish.

Runs the phases per entity defined in the project config, generating SQL and
executing it against the backend. Idempotency requirement: running twice produces
identical golden tables (requirements §8.3).
"""

from __future__ import annotations

from whmdm.config import EntityConfig, ProjectConfig


class Pipeline:
    def __init__(self, config: ProjectConfig) -> None:
        self.config = config

    def run(self) -> None:
        """Run every phase, for every entity defined in the config."""
        for entity in self.config.entities:
            self.run_entity(entity)

    def run_entity(self, entity: EntityConfig) -> None:
        self.standardize(entity)
        self.block_and_match(entity)
        self.survive(entity)
        self.publish(entity)

    def standardize(self, entity: EntityConfig) -> None:
        raise NotImplementedError("Phase 2")

    def block_and_match(self, entity: EntityConfig) -> None:
        raise NotImplementedError("Phase 3: writes map_<entity>")

    def survive(self, entity: EntityConfig) -> None:
        raise NotImplementedError("Phase 4: builds golden record from survivorship rules")

    def publish(self, entity: EntityConfig) -> None:
        raise NotImplementedError("Phase 4-5: materialize golden_/map_/exceptions_/hist_ tables")
