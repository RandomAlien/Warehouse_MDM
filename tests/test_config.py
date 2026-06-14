"""Phase 1: YAML config parses and validates into a PipelineConfig."""

import pytest


@pytest.mark.skip(reason="Phase 1 not implemented")
def test_example_config_loads():
    from whmdm.config import load_config

    cfg = load_config("configs/example_customer.yml")
    assert cfg.entity == "customer"
    assert cfg.backend == "duckdb"
    assert len(cfg.sources) == 2
