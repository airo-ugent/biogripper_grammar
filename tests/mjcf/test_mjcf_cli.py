import json
import pathlib

import mujoco
from typer.testing import CliRunner

from biogripper.cli import app

FIX = "tests/fixtures/vertebral_3finger.json"


def test_cli_writes_loadable_models(tmp_path):
    runner = CliRunner()
    for scene in ("ur5e", "gen3", "none"):
        out = tmp_path / f"model_{scene}.xml"
        res = runner.invoke(app, ["mjcf", FIX, "--out", str(out), "--scene", scene, "--platform-height", "0.8"])
        assert res.exit_code == 0, res.output
        m = mujoco.MjModel.from_xml_path(str(out))
        assert mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "platform") >= 0


def test_cli_rejects_unknown_scene(tmp_path):
    res = CliRunner().invoke(app, ["mjcf", FIX, "--out", str(tmp_path / "m.xml"), "--scene", "panda"])
    assert res.exit_code != 0


def test_cli_keeps_restricted_designs_in_the_restricted_folder(tmp_path, monkeypatch):
    import biogripper.compiler.mjcf.cli as mcli
    from biogripper.grammar.bricks import load_registry

    # a registry in which the fixture's segment family is flagged restricted
    reg = load_registry()
    reg["vertebra"] = reg["vertebra"].model_copy(update={"restricted": True})
    monkeypatch.setattr(mcli, "load_registry", lambda *a, **k: reg)
    d = json.loads(pathlib.Path(FIX).read_text())
    p = tmp_path / "restricted.json"
    p.write_text(json.dumps(d))
    res = CliRunner().invoke(app, ["mjcf", str(p), "--out", str(tmp_path / "m.xml")])
    assert res.exit_code == 2
    assert "assets/restricted/out" in res.output
