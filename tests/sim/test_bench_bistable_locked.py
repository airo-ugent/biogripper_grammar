"""tip_bistable on the tips bench with the pitch locked and the printed leaf travel
(sim-engineer, 2026-10-20, docs/research/2026-10-20-bistable-bench.md), and the pad_core
stiffness review of the same pass."""

import copy
import math

import mujoco
import pytest
from build123d import Axis

from biogripper.compiler.cad.base import load_cad
from biogripper.compiler.cad.tips import PadCoreCAD
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.sim import bench as B


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


def _cfg(lock: bool, travel: str) -> dict:
    cfg = copy.deepcopy(B.load_bench_config())
    op = cfg["groups"]["tips"].setdefault("options", {})
    op["pitch_lock_exempt"] = {"enabled": lock}
    op["bistable_leaf_travel"] = travel
    return cfg


# ------------------------------------------------------------------ tip_bistable


def test_bench_geometry_is_the_template_part(reg):
    """`bistable_geometry` against the built part: crown face at H / 2, block tops pad + rise under it."""
    g = B.bistable_geometry(18.0)
    part = load_cad(reg["tip_bistable"]).build({"snap_n": 4, "material": "tpu95a"})
    assert part.bounding_box().max.Z == pytest.approx(5.0, abs=1e-3)
    tops = [f.center().Z for f in part.faces().filter_by(Axis.Z)
            if abs(f.center().X) > 9.0 - g["block_mm"] / 2 - 0.5]
    assert 5.0 - max(tops) == pytest.approx(g["recess_mm"], abs=1e-3)
    assert g["inversion_mm"] == pytest.approx(2 * g["rise_mm"])
    assert g["proud_after_mm"] == pytest.approx(g["recess_mm"] - g["inversion_mm"])
    assert g["proud_after_mm"] > 0.7


def test_version_6_locks_the_bistable_with_the_printed_travel(reg, cal):
    """bench.yaml as committed (version 6, 2026-10-23): tip_bistable dragged pitch-locked with the
    inversion travel; with both options off the version-5 bench (pitch hinge, pad + rise) is back."""
    cfg = B.load_bench_config()
    op = cfg["groups"]["tips"]["options"]
    assert op["pitch_lock_exempt"] == {"enabled": True} and op["bistable_leaf_travel"] == "inversion"
    assert B.pitch_locked("tip_bistable", reg, cfg["groups"]["tips"])
    m, bed = B.tip_model("tip_bistable", {"snap_n": 4}, reg, cal, cfg, lock_pitch=True)
    assert B._id(m, mujoco.mjtObj.mjOBJ_JOINT, "pitch") < 0
    assert bed["leaf"]["travel_mm"] == pytest.approx(B.bistable_geometry(18.0)["inversion_mm"])
    v5 = _cfg(False, "pad_plus_rise")
    m, bed = B.tip_model("tip_bistable", {"snap_n": 4}, reg, cal, v5)
    assert B._id(m, mujoco.mjtObj.mjOBJ_JOINT, "pitch") >= 0
    assert bed["leaf"]["travel_mm"] == pytest.approx(B.bistable_geometry(18.0)["recess_mm"])


def test_locked_only_for_the_exempt_brick(reg):
    gc = _cfg(True, "inversion")["groups"]["tips"]
    assert B.pitch_locked("tip_bistable", reg, gc)
    assert not any(B.pitch_locked(f, reg, gc) for f in gc["families"] if f != "tip_bistable")
    assert not B.pitch_locked("tip_bistable", reg, _cfg(False, "inversion")["groups"]["tips"])


def test_inversion_travel_and_hard_stop(reg, cal):
    m, _ = B.tip_model("tip_bistable", {"snap_n": 4}, reg, cal, _cfg(True, "inversion"), lock_pitch=True)
    j = B._id(m, mujoco.mjtObj.mjOBJ_JOINT, "leaf_j")
    assert m.jnt_range[j][1] * 1000 == pytest.approx(B.bistable_geometry(18.0)["inversion_mm"], rel=1e-5)
    assert m.jnt_solref[j][0] == pytest.approx(0.002)
    assert B._id(m, mujoco.mjtObj.mjOBJ_JOINT, "pitch") < 0


def test_bad_travel_mode_is_rejected(reg, cal):
    with pytest.raises(ValueError, match="bistable_leaf_travel"):
        B.tip_model("tip_bistable", {"snap_n": 4}, reg, cal, _cfg(True, "frame"))


def test_locked_snapped_crown_is_the_only_contact(reg, cal):
    """snap_n 4 under the 5 N press: the leaf inverts, the crown pad stays 0.76 mm proud, so the
    patch is the crown (24 cells of 2 x 2 mm) and the frame ends never touch the plane; with the
    version-5 travel (pad + rise) they do."""
    p = {"snap_n": 4, "material": "tpu95a"}
    r = B.bench("tip_bistable", p, cal, reg=reg, cfg=_cfg(True, "inversion"))
    assert r.valid, r.reason
    crown = sum(1 for c in B._pad_cells("tip_bistable", p, _cfg(True, "inversion")["groups"]["tips"])["cells"]
                if c["leaf"])
    assert r.d1 == pytest.approx(4.0 * crown)
    assert r.metrics["pitch_locked"] and r.metrics["pitch_deg"] == 0.0 and r.metrics["on_stop_fraction"] == 0.0
    assert r.metrics["leaf_snapped_plane"]
    assert r.metrics["leaf_travel_plane_mm"] == pytest.approx(B.bistable_geometry(18.0)["inversion_mm"], abs=0.05)
    old = B.bench("tip_bistable", p, cal, reg=reg, cfg=_cfg(True, "pad_plus_rise"))
    assert old.d1 > r.d1 + 20.0      # frame cells in contact after the snap


def test_locked_strong_leaf_holds(reg, cal):
    """snap_n 10 over the 5 N press: no snap, the crown stays at rest (hard stop, no overshoot)."""
    r = B.bench("tip_bistable", {"snap_n": 10, "material": "tpu95a"}, cal, reg=reg, cfg=_cfg(True, "inversion"))
    assert r.valid, r.reason
    assert not r.metrics["leaf_snapped_plane"]
    assert abs(r.metrics["leaf_travel_plane_mm"]) < 0.02


# ------------------------------------------------------------------ pad_core review


def _core(core, **kw):
    p = {"core": core, "length_mm": 18.0, "width_mm": 16.0, "height_mm": 10.0, **kw}
    return B.core_stiffness(p, 26.0), PadCoreCAD().geometry(p)


def test_core_order_at_the_coupon_parameters():
    """coupons.yaml pad_core: pc_lamella (defaults) < pc_auxetic (6 mm cells) < pc_post, at the
    values quoted in the coupon (8.7, 57 and 662 N/mm, E 26 MPa, factor 1)."""
    lam, _ = _core("lamella")
    aux, _ = _core("auxetic_rib", cell_mm=6.0)
    post, _ = _core("buckling_post")
    assert lam["total_nmm"] == pytest.approx(8.7, abs=0.1)
    assert aux["total_nmm"] == pytest.approx(56.6, abs=0.5)
    assert post["total_nmm"] == pytest.approx(661.8, abs=1.0)
    assert lam["total_nmm"] < aux["total_nmm"] < post["total_nmm"]
    # the default 3 mm auxetic cells sit between too (stubbier ribs, 21.9 deg)
    aux3, _ = _core("auxetic_rib")
    assert lam["total_nmm"] < aux3["total_nmm"] < post["total_nmm"]


def test_lamella_sheet_by_hand():
    """One 45 deg sheet clamped at the base and guided at the skin, free to shift: ka kt / (ka s^2 + kt c^2)."""
    cs, g = _core("lamella")
    a = math.radians(g["lean_deg"])
    length = g["hc"] / math.cos(a)
    ka = 26.0 * g["t"] * g["W"] / length               # E t W / l, N/mm
    kt = 26.0 * g["W"] * g["t"] ** 3 / length ** 3       # 12 E I / l^3 with I = W t^3 / 12
    k = ka * kt / (ka * math.sin(a) ** 2 + kt * math.cos(a) ** 2)
    assert cs["inner"][0] == pytest.approx(k)
    assert len(cs["inner"]) == len(g["members"])


def test_auxetic_rib_runs_in_series_by_hand():
    cs, g = _core("auxetic_rib", cell_mm=6.0)
    a, runs = math.radians(g["lean_deg"]), int(g["segments"])
    length = g["hc"] / runs / math.cos(a)
    ka, kt = 26.0 * g["t"] * g["W"] / length, 26.0 * g["W"] * g["t"] ** 3 / length ** 3
    assert cs["inner"][0] == pytest.approx(ka * kt / (ka * math.sin(a) ** 2 + kt * math.cos(a) ** 2) / runs)


def test_platen_friction_stiffens_only_the_lamella():
    """Pressed on a flat with friction the lamella skin cannot shift freely: 20.7 N/mm at mu 0.6
    (2.4 x the free value), every sheet's axial stiffness once stuck (mu >= Kns / Kss = 0.97)."""
    lam, _ = _core("lamella")
    assert B.core_press_nmm(lam, 0.0) == pytest.approx(lam["total_nmm"])
    assert B.core_press_nmm(lam, 0.6) == pytest.approx(20.7, abs=0.1)
    sh = lam["sheet"]
    stuck = sh["n"] * (sh["ka"] * 0.5 + sh["kt"] * 0.5)
    assert B.core_press_nmm(lam, 1.0) == pytest.approx(stuck)
    for core, kw in (("auxetic_rib", {"cell_mm": 6.0}), ("buckling_post", {})):
        cs, _ = _core(core, **kw)
        assert B.core_press_nmm(cs, 0.6) == pytest.approx(cs["total_nmm"])


def test_bench_core_uses_the_bench_section(reg, cal):
    """`_pad_cells` hands the bench's own section to `core_stiffness` (a wider bench pad is stiffer)."""
    cfg = copy.deepcopy(B.load_bench_config())
    gc = cfg["groups"]["tips"]
    a = B._pad_cells("pad_core", {"core": "lamella"}, gc, cal)["core"]["total_nmm"]
    gc["width_mm"] = 20.0
    b = B._pad_cells("pad_core", {"core": "lamella"}, gc, cal)["core"]["total_nmm"]
    assert b == pytest.approx(a * 20.0 / 16.0, rel=1e-6)
