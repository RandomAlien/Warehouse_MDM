"""Acceptance criteria §8.3 / §8.6."""

import pytest


@pytest.mark.skip(reason="needs full pipeline")
def test_running_pipeline_twice_produces_identical_golden_tables():
    ...


@pytest.mark.skip(reason="needs full pipeline")
def test_no_full_table_pulls_into_python_memory():
    """Verify the pipeline never materializes a full source table in Python."""
    ...
