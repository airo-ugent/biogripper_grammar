"""Render pipeline: geometry extraction, camera fit, scene assembly, CLI guards."""

from __future__ import annotations

import json
import pathlib
import re

import mujoco
import numpy as np
import pytest
from typer.testing import CliRunner

from biogripper.cli import app
from biogripper.viz import geoms
from biogripper.viz.mitsuba_render import fit_camera
from biogripper.viz.still import RestrictedContent, check_unrestricted

FIXTURE = pathlib.Path(__file__).resolve().parents[1] / "fixtures/vertebral_3finger.json"

TINY = """<mujoco><asset>
  <mesh name="tet" vertex="0 0 0  0.01 0 0  0 0.01 0  0 0 0.01"/></asset>
<worldbody>
  <geom name="floor" type="plane" size="0 0 0.1"/>
  <body name="mount" pos="0 0 0.1">
    <geom name="mount_geom" type="cylinder" size="0.02 0.004"/>
    <body name="f0_root">
      <geom name="f0_root_geom" type="box" size="0.01 0.01 0.01"/>
      <geom name="f0_root_vis" type="mesh" mesh="tet" group="2" contype="0" conaffinity="0"/>
    </body>
    <body name="f0_tip" pos="0 0 0.03">
      <geom name="f0_tip_geom" type="capsule" size="0.003 0.01"/>
    </body>
  </body>
  <body name="ur5e/link"><geom name="arm_geom" type="sphere" size="0.05" pos="1 0 0"/>
    <geom name="arm_col" type="sphere" size="0.05" group="3"/></body>
  <flexcomp name="sp" type="grid" dim="3" count="3 3 2" spacing="0.01 0.01 0.01" pos="0.3 0 0.02"
            radius="0.001" mass="0.01"><edge equality="true"/></flexcomp>
</worldbody></mujoco>"""


def _tiny():
    m = mujoco.MjModel.from_xml_string(TINY)
    d = mujoco.MjData(m)
    mujoco.mj_forward(m, d)
    return m, d


def test_ply_writer_sizes(tmp_path):
    V = np.random.default_rng(0).random((5, 3))
    F = np.array([[0, 1, 2], [2, 3, 4]])
    p = tmp_path / "a.ply"
    geoms.write_ply(p, V, F, np.ones((5, 3)))
    raw = p.read_bytes()
    head, body = raw.split(b"end_header\n", 1)
    assert b"element vertex 5" in head and b"element face 2" in head and b"property float nx" in head
    assert len(body) == 5 * 6 * 4 + 2 * (1 + 12)


def test_extract_kinds_materials_and_visibility(tmp_path):
    m, d = _tiny()
    items = geoms.extract(m, d, geoms.MeshCache(tmp_path), {"f0_root": "pla", "f0_tip": "tpu95a", "mount": "pla"})
    by = {it.name: it for it in items}
    assert "f0_root_geom" not in by                     # replaced by its visual mesh
    assert by["f0_root_vis"].kind == "mesh" and by["f0_root_vis"].material == "pla"
    assert pathlib.Path(by["f0_root_vis"].mesh).exists()
    assert by["f0_tip_geom"].kind == "capsule" and by["f0_tip_geom"].material == "tpu95a"
    assert by["mount_geom"].kind == "cylinder"
    assert by["floor"].kind == "plane" and by["floor"].material == "floor"
    assert by["arm_geom"].material == "arm" and "arm_col" not in by     # group 3 hidden
    assert by["sp"].kind == "trimesh" and by["sp"].faces.shape[1] == 3
    assert by["f0_tip_geom"].subject and not by["arm_geom"].subject
    np.testing.assert_allclose(by["f0_tip_geom"].M[:3, 3], d.geom_xpos[m.geom("f0_tip_geom").id])


def test_part_names_to_bodies(tmp_path):
    assert geoms.body_name_of_part("f2_seg03") == "f2_seg3"
    assert geoms.body_name_of_part("wrist") == "w_seg0"
    assert geoms.body_name_of_part("f0_tip") == "f0_tip"
    cj = tmp_path / "compile.json"
    cj.write_text(json.dumps({"design_id": "x", "parts": [{"name": "f0_seg10", "material": "tpu95a"},
                                                         {"name": "f0_root", "material": "pla"}]}))
    assert geoms.materials_from_compile(cj) == {"f0_seg10": "tpu95a", "f0_root": "pla"}


def test_design_materials():
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.schema import Design

    d = Design.model_validate_json(FIXTURE.read_text())
    mats = geoms.gripper_materials(d, load_registry())
    assert mats["f0_seg0"] == "tpu95a" and mats["f2_tip"] == "tpu95a"
    assert mats["hub"] in ("pla", "petg")


@pytest.mark.parametrize("aspect", [4 / 3, 16 / 9])
def test_camera_keeps_points_in_view(aspect):
    P = np.random.default_rng(1).normal(size=(200, 3)) * [0.05, 0.02, 0.1] + [0.4, 0, 1.0]
    cam = fit_camera(P, azimuth_deg=30, elevation_deg=20, fov_deg=35, aspect=aspect)
    o, t = np.array(cam.origin), np.array(cam.target)
    f = (t - o) / np.linalg.norm(t - o)
    r = np.cross(f, [0, 0, 1.0])
    r /= np.linalg.norm(r)
    u = np.cross(r, f)
    rel = P - o
    depth = rel @ f
    assert np.all(depth > 0)
    th = np.tan(np.radians(35) / 2)
    assert np.all(np.abs(rel @ r) / depth <= th + 1e-9)
    assert np.all(np.abs(rel @ u) / depth <= th / aspect + 1e-9)


def test_still_refuses_restricted(tmp_path):
    with pytest.raises(RestrictedContent):
        check_unrestricted(tmp_path / "compile.json", {"restricted": True, "parts": []})
    with pytest.raises(RestrictedContent):
        check_unrestricted(tmp_path / "compile.json", {"restricted": False, "parts": [{"restricted": True}]})
    check_unrestricted(tmp_path / "compile.json", {"restricted": False, "parts": [{"restricted": False}]})


def _flag_restricted(monkeypatch, family: str) -> None:
    """Registry in which brick `family` is `restricted: true` (no real brick is restricted)."""
    import biogripper.grammar.bricks as B

    real = B.load_registry

    def load(*a, **k):
        reg = real(*a, **k)
        reg[family] = reg[family].model_copy(update={"restricted": True})
        return reg

    monkeypatch.setattr(B, "load_registry", load)


def test_sim_cli_refuses_restricted_design(tmp_path, monkeypatch):
    _flag_restricted(monkeypatch, "vertebra")
    d = json.loads(FIXTURE.read_text())
    d["wrist"] = {"type": "wrist", "params": {"family": "vertebra"}}   # restricted family
    p = tmp_path / "design.json"
    p.write_text(json.dumps(d))
    res = CliRunner().invoke(app, ["render", "sim", str(p), "--out", str(tmp_path / "x.mp4")])
    assert res.exit_code == 2
    assert not (tmp_path / "x_frames").exists()


def test_sim_cli_core_budget(tmp_path):
    res = CliRunner().invoke(app, ["render", "sim", str(FIXTURE), "--out", str(tmp_path / "x.mp4"),
                                   "--processes", "16", "--threads", "8"])
    assert res.exit_code != 0


def test_curl_rollout_records_frames(tmp_path):
    from biogripper.compiler.mjcf.calibration import CalibParams
    from biogripper.grammar.bricks import load_registry
    from biogripper.grammar.schema import Design
    from biogripper.viz import rollout

    reg = load_registry()
    d = rollout.select_fingers(Design.model_validate_json(FIXTURE.read_text()), [0])
    frames, meta = rollout.curl(d, reg, CalibParams.load(), cache=geoms.MeshCache(tmp_path), fps=10,
                                seconds=0.5, g_max=0.3)
    assert len(frames) == 5 and not meta["unstable"]
    tips = [next(it for it in fr if it.name == "f0_tip_geom").M[:3, 3] for fr in frames]
    assert np.linalg.norm(tips[-1] - tips[0]) > 1e-3       # the finger moved


def test_scene_dict_shapes(tmp_path):
    pytest.importorskip("mitsuba")
    from biogripper.viz import mitsuba_render as MR

    MR._variant()
    m, d = _tiny()
    items = geoms.extract(m, d, geoms.MeshCache(tmp_path), {"f0_root": "petg"})
    cam = fit_camera(geoms.subject_points([items]))
    sc = MR.scene_dict(items, cam, 32, 24, 4, tmpdir=str(tmp_path), ground_z=0.0, scale=0.1)
    shapes = {k: v["type"] for k, v in sc.items() if re.fullmatch(r"s\d{4}[ab]?", k)}
    assert {"ply", "cylinder", "disk", "sphere"} <= set(shapes.values())
    assert "ground" in sc and "rectangle" not in shapes.values()      # the floor plane is replaced


def test_tiny_render(tmp_path):
    pytest.importorskip("mitsuba")
    from biogripper.viz import mitsuba_render as MR

    m, d = _tiny()
    items = geoms.extract(m, d, geoms.MeshCache(tmp_path), {})
    cam = fit_camera(geoms.subject_points([items]))
    _secs, variant = MR.render_single(items, tmp_path / "t.png", threads=4, cam=cam, width=32, height=24, spp=4,
                                     ground_z=0.0, scale=0.1)
    assert (tmp_path / "t.png").stat().st_size > 100 and variant in MR.VARIANTS


def test_sheet_subdivision_and_shell():
    """A 2D flex is drawn smoothed (Loop) and with its vertex radius as half thickness, closed."""
    import trimesh

    from biogripper.viz.geoms import loop_subdivide, thicken_sheet

    n = 5
    xy = np.stack(np.meshgrid(np.arange(n), np.arange(n), indexing="ij"), -1).reshape(-1, 2) * 0.01
    V = np.c_[xy, np.zeros(len(xy))]
    F = []
    for i in range(n - 1):
        for j in range(n - 1):
            a, b, c, e = i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1
            F += [(a, b, c), (a, c, e)]
    V1, F1 = loop_subdivide(V, np.array(F))
    assert len(F1) == 4 * len(F) and len(V1) == len(V) + 56          # 56 edges in a 5 x 5 grid
    assert np.allclose(V1[:, 2], 0.0) and V1[:, :2].min() >= -1e-12 and V1[:, :2].max() <= 0.04 + 1e-12
    S, FS = thicken_sheet(V1, F1, 0.0014)
    tm = trimesh.Trimesh(S, FS, process=True)
    assert tm.is_watertight and tm.is_winding_consistent
    assert np.ptp(S[:, 2]) == pytest.approx(0.0028)
