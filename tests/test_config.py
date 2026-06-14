"""Phase 1: the project YAML parses and validates into a ProjectConfig."""

import pytest


@pytest.mark.skip(reason="Phase 1 not implemented")
def test_template_config_loads():
    from whmdm.config import load_config

    cfg = load_config("src/whmdm/templates/config.yml")
    assert cfg.backend == "snowflake"
    assert {s.name for s in cfg.sources} == {"onekey", "veeva"}

    entities = {e.name: e for e in cfg.entities}
    assert set(entities) == {"HCP", "HCO"}

    hcp = entities["HCP"]
    npi = next(a for a in hcp.attributes if a.name == "NPI")
    assert npi.identifier is True
    address = next(a for a in hcp.attributes if a.name == "Address")
    assert address.type == "Nested"
    assert any(sub.name == "City" for sub in address.attributes)
    assert hcp.source_mappings[0].source == "onekey"
