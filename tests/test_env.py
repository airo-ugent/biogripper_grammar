import importlib
import os
import shutil

import pytest


def test_core_imports():
    for m in ["pydantic", "yaml", "numpy", "networkx", "build123d", "trimesh", "mujoco", "openai", "httpx"]:
        importlib.import_module(m)

def test_mujoco_version_pinned():
    import mujoco
    major, minor = (int(x) for x in mujoco.__version__.split(".")[:2])
    assert (major, minor) == (3, 15)

def test_qwen_env_present():
    url = os.environ.get("QWEN_BASE_URL")  # local, so a failure does not print os.environ (secrets)
    assert url, "export QWEN_BASE_URL=http://127.0.0.1:8084/v1"
    # QWEN_MODELS is optional; default order qwen3.8-flash-next, then qwen3.8-27b (D12)

def test_scout_keys_present():
    # Deviation from the plan (2026-10-14): the scout keys do not exist yet; skip unless
    # BIOGRIPPER_REQUIRE_KEYS=1 makes their absence a failure.
    have = bool(os.environ.get("OPENALEX_API_KEY") and os.environ.get("S2_API_KEY"))
    if not have and os.environ.get("BIOGRIPPER_REQUIRE_KEYS") != "1":
        pytest.skip("OPENALEX_API_KEY and S2_API_KEY not set yet (requested from the humans); "
                    "set BIOGRIPPER_REQUIRE_KEYS=1 to fail instead")
    assert have, "export OPENALEX_API_KEY and S2_API_KEY (in ~/.config/biogripper/env)"

SLICE_SH = os.path.expanduser("~/tools/bambu-agent/scripts/slice.sh")

def test_slicer_present_or_declared_absent():
    studio = os.environ.get("BAMBU_STUDIO", os.path.expanduser("~/.local/share/bambu-agent/BambuStudio/AppRun"))
    no_slicer = os.environ.get("BIOGRIPPER_NO_SLICER") == "1"
    assert (os.path.exists(SLICE_SH) and os.path.exists(studio)) or no_slicer

def test_bambu_cli_and_qwen_task_on_path():
    assert shutil.which("bambu"), "install ~/tools/bambu-agent (install.sh)"
    assert shutil.which("qwen-task"), "qwen-task missing from ~/.local/bin"

def test_qwen_libraries():
    importlib.import_module("ribs"); importlib.import_module("openpyxl")

def test_pyribs_grid_archive_roundtrip():
    import numpy as np
    from ribs.archives import GridArchive
    archive = GridArchive(solution_dim=3, dims=[6, 5, 5], ranges=[(0, 6), (0, 1), (0, 1)])
    sol = np.array([[0.1, 0.2, 0.3]])
    archive.add(sol, objective=np.array([1.5]), measures=np.array([[2.5, 0.5, 0.5]]))
    assert len(archive) == 1
    elites = archive.retrieve(np.array([[2.5, 0.5, 0.5]]))
    occupied, data = elites
    assert occupied[0]
    assert np.allclose(data["solution"][0], sol[0])
    assert data["objective"][0] == pytest.approx(1.5)

def test_cli_version():
    from typer.testing import CliRunner

    from biogripper import __version__
    from biogripper.cli import app
    result = CliRunner().invoke(app, ["version"])
    assert result.exit_code == 0
    assert __version__ in result.stdout
