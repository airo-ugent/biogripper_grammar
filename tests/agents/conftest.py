import pytest


@pytest.fixture(autouse=True)
def _usage_to_tmp(tmp_path, monkeypatch):
    """Tests never write to experiments/usage.csv."""
    p = tmp_path / "usage.csv"
    monkeypatch.setenv("BIOGRIPPER_USAGE", str(p))
    return p


@pytest.fixture
def usage_file(_usage_to_tmp):
    return _usage_to_tmp
