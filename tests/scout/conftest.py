import pytest


@pytest.fixture(autouse=True)
def _isolated(tmp_path, monkeypatch):
    """Tests never write to the real scout cache or usage log, and never wait on rate limits."""
    monkeypatch.setenv("BIOGRIPPER_SCOUT_CACHE", str(tmp_path / "cache"))
    monkeypatch.setenv("BIOGRIPPER_SCOUT_RATE_SCALE", "0")
    monkeypatch.setenv("BIOGRIPPER_USAGE", str(tmp_path / "usage.csv"))
    for k in ("OPENALEX_API_KEY", "S2_API_KEY", "OPENALEX_MAILTO"):
        monkeypatch.delenv(k, raising=False)
