import itertools
import math
import pathlib

import pytest
import yaml

from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry

SOURCES = ("default", "datasheet", "derived", "default-law")


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


def test_every_value_carries_a_source(cal):
    leaves = cal.leaves()
    assert len(leaves) > 30
    for path, leaf in leaves:
        src = str(leaf.get("source", ""))
        assert src in SOURCES or src.startswith("fitted "), (path, src)


def test_plan_accessors(cal):
    assert cal.joint_stiffness("vertebra", "tpu95a") == 40.0
    assert cal.joint_stiffness("vertebra", "tpu95a", "half_round_lock") == 60.0
    assert cal.joint_stiffness("vertebra", "petg", "half_round_lock") == 400.0     # falls back to default
    assert cal.joint_stiffness("unknown_family", "tpu95a") == 50.0
    assert cal.joint_damping("fin_ray", "tpu95a") == 1.0
    assert cal.joint_damping("vertebra", "pla") == 1.0                             # file default
    assert cal.tendon_friction("tpu_strip") == 0.30
    assert cal.pad_friction("pad_scales") == 1.0


def test_wrist_joint_table(cal):
    assert cal.joint_stiffness("wrist", "tpu95a") == pytest.approx(62.2)
    assert cal.joint_damping("wrist", "tpu95a") == pytest.approx(52.8)
    assert cal.source_of("joint_stiffness_nmm_per_rad", "wrist", "tpu95a", "default") == "default"


def test_servos_cover_every_model_the_bricks_name(cal):
    reg = load_registry()
    named = set()
    for spec in reg.values():
        if "servo" in spec.params and spec.params["servo"].enum:
            named |= set(spec.params["servo"].enum)
    assert named == {"xl330_m288", "xc330_m288", "xm430_w350", "ax12a"}   # ax12a: spool, 2026-11-03
    doc = yaml.safe_load(pathlib.Path("hardware/servos.yaml").read_text())
    assert "inventory pending" in doc["status"]
    for name in named:
        sv = cal.servo(name)
        assert sv.sources["stall_torque_nm"] == "datasheet"
        table = next(s.model_extra["mass_servo_g"] for s in reg.values()
                     if name in ((s.model_extra or {}).get("mass_servo_g") or {}))
        assert sv.mass_kg == pytest.approx(table[name] / 1000)
    xl = cal.servo("xl330_m288")
    assert (xl.stall_torque_nm, xl.supply_v) == (0.52, 5.0)
    assert xl.no_load_speed_rad_s == pytest.approx(103 * 2 * math.pi / 60)
    # kp derived from the default Position P Gain: stall x (gain / 128) x (4096 / 2 pi) / 885
    assert xl.kp_nm_per_rad == pytest.approx(0.52 * 400 / 128 * 4096 / (2 * math.pi) / 885, abs=1e-3)
    assert cal.servo("xm430_w350").stall_torque_nm == 4.1


def test_servo_lines_cite_the_emanual():
    lines = [ln for ln in pathlib.Path("hardware/servos.yaml").read_text().splitlines()
             if ln.startswith("    ") and ":" in ln and not ln.strip().startswith(("#", "in_inventory"))]
    assert lines
    for ln in lines:
        assert "robotis.com" in ln, ln


def _defaults(reg, family, **kw):
    from biogripper.grammar.bricks import with_defaults
    from biogripper.grammar.schema import Brick

    p = with_defaults(Brick(type=family), reg[family])
    p.setdefault("index", 0)
    p.update(kw)
    return p


def test_stiffness_laws(cal):
    """Task 14b laws (docs/decisions/2026-10-14-brick-benches.md): beam laws with factor 1,
    anchored factors that keep the previous defaults at the family's default brick."""
    reg = load_registry()
    assert cal.modulus_mpa("petg") == 2000.0
    for fam in ("flexure", "vertebra", "fin_ray", "jamming_string", "log_spiral"):
        assert cal.source_of("joint_stiffness_law", fam, "factor") == "default-law"
    k = cal.segment_stiffness("flexure", _defaults(reg, "flexure"))
    assert k == pytest.approx(26.0 * 16.0 * 0.8 ** 3 / (12 * 2.5))
    assert cal.segment_stiffness("flexure", _defaults(reg, "flexure", hinge_mm=1.2)) == pytest.approx(k * 1.5 ** 3)
    assert cal.segment_stiffness("flexure", _defaults(reg, "flexure", material="petg")) == pytest.approx(k * 2000 / 26)
    v = cal.segment_stiffness("vertebra", _defaults(reg, "vertebra"))
    # a 1.2 mm TPU web prints solid (three walls, 0.971 mm effective shell per face): phi = 1
    assert v == pytest.approx(26.0 * 1.0 * 18.0 * 1.2 ** 3 / (12 * 10.0))
    assert cal.segment_stiffness("vertebra", _defaults(reg, "vertebra"), "half_round_lock") == pytest.approx(1.5 * v)
    # a 2.4 mm web: shell 2 x 0.971 / 2.4, the rest at 1.655 x 8 % infill
    s = 2 * 0.794 * 1.2234 / 2.4
    phi = s + (1 - s) * 1.655 * 0.08
    assert cal.segment_stiffness("vertebra", _defaults(reg, "vertebra", wall_mm=2.4)) == pytest.approx(
        8 * v * phi, rel=1e-3)
    f = cal.segment_stiffness("fin_ray", _defaults(reg, "fin_ray"))
    assert cal.segment_stiffness("fin_ray", _defaults(reg, "fin_ray", rib_count=12)) == pytest.approx(1.5 * f)
    # anchored laws keep the previous table value at the default brick
    jam = _defaults(reg, "jamming_string")
    assert cal.segment_stiffness("jamming_string", jam) == pytest.approx(10.0, rel=1e-4)
    assert cal.segment_stiffness("jamming_string", {**jam, "bead_count": 4}) == pytest.approx(5.0, rel=1e-4)
    assert cal.segment_stiffness("log_spiral", _defaults(reg, "log_spiral")) == pytest.approx(35.0, rel=1e-4)
    assert cal.segment_stiffness("log_spiral", _defaults(reg, "log_spiral", index=1)) == pytest.approx(
        35.0 * 0.88 ** 4, rel=1e-4)
    # families without a law keep the table
    assert cal.segment_stiffness("wrist", {"material": "tpu95a"}) == cal.joint_stiffness("wrist", "tpu95a")


def test_geometric_stops():
    from biogripper.compiler.mjcf.build_mjcf import DEFAULT_RANGE_DEG, _range_deg

    reg = load_registry()
    assert _range_deg(_defaults(reg, "vertebra"), "vertebra") == 30.0          # half the 60 deg wedge
    assert _range_deg(_defaults(reg, "flexure"), "flexure") == pytest.approx(
        math.degrees(2 * math.atan(2.5 / (2 * (16.0 - 0.8)))))
    for fam in ("fin_ray", "log_spiral", "jamming_string"):
        assert _range_deg(_defaults(reg, fam), fam) == DEFAULT_RANGE_DEG


# --- passive wrist laws (docs/decisions/2026-10-14-passive-wrist-stiffness-laws.md) -------


def _scaled(cal, family, factor):
    import copy

    c = CalibParams(copy.deepcopy(cal.data), cal.servo_data)
    c.data["joint_stiffness_law"][family]["factor"]["value"] = factor
    return c


def test_cross_flexure_law(cal):
    from biogripper.compiler.mjcf.calibration import cross_pivot_stiffness_nmm

    reg = load_registry()
    assert cal.source_of("joint_stiffness_law", "wrist_cross_flexure", "factor") == "default"
    assert cal.stiffness_law("wrist_cross_flexure")["factor"]["value"] == 1.0
    p = _defaults(reg, "wrist_cross_flexure")
    k, src = cal.passive_wrist_stiffness("wrist_cross_flexure", p)
    # uniform blades: 8 E I / L (four times the separate-strip 2 E I / L)
    assert src == "law:wrist_cross_flexure"
    assert k == pytest.approx(8 * 2000.0 * (8.0 * 1.2 ** 3 / 12) / 20.0, rel=1e-9)
    assert k == pytest.approx(921.6, rel=1e-9)
    # monotone in blade thickness (t^3 at taper 1), width, inverse length; taper softens
    ts = [cal.passive_wrist_stiffness("wrist_cross_flexure", {**p, "blade_t_mm": t})[0] for t in (0.8, 1.2, 1.6, 2.0, 2.5)]
    assert all(b > a for a, b in itertools.pairwise(ts))
    assert ts[3] / ts[0] == pytest.approx((2.0 / 0.8) ** 3)
    assert cal.passive_wrist_stiffness("wrist_cross_flexure", {**p, "blade_w_mm": 16.0})[0] == pytest.approx(2 * k)
    assert cal.passive_wrist_stiffness("wrist_cross_flexure", {**p, "blade_len_mm": 40.0})[0] == pytest.approx(k / 2)
    tapered = [cross_pivot_stiffness_nmm(2000.0, 8.0, 1.2, 20.0, tau) for tau in (1.0, 0.8, 0.6, 0.4)]
    assert all(b < a for a, b in itertools.pairwise(tapered))
    # bounded by the uniform pivots at the crossing thickness and at the root thickness
    assert cross_pivot_stiffness_nmm(2000.0, 8.0, 0.48, 20.0) < tapered[-1] < tapered[0]
    for t in (0.8, 2.5):                                       # monotone in t at a taper too
        assert cross_pivot_stiffness_nmm(2000.0, 8.0, t, 20.0, 0.4) < cross_pivot_stiffness_nmm(2000.0, 8.0, t + 0.1, 20.0, 0.4)
    # the material modulus
    assert cal.passive_wrist_stiffness("wrist_cross_flexure", {**p, "material": "pla"})[0] == pytest.approx(k * 3500 / 2000)
    assert cal.passive_wrist_stiffness("wrist_cross_flexure", {**p, "material": "tpu95a"})[0] == pytest.approx(k * 26 / 2000)
    # the scale factor applies
    assert _scaled(cal, "wrist_cross_flexure", 0.5).passive_wrist_stiffness("wrist_cross_flexure", p)[0] == \
        pytest.approx(0.5 * k)


def test_waterbomb_ring_law(cal):
    from biogripper.compiler.cad.passive_wrist import CREASE_BAND_MM, WristWaterbombCAD
    from biogripper.compiler.mjcf.calibration import WB_CREASE_BAND_MM, waterbomb_ring

    assert WB_CREASE_BAND_MM == CREASE_BAND_MM
    reg = load_registry()
    assert cal.source_of("joint_stiffness_law", "wrist_waterbomb", "factor") == "default"
    p = _defaults(reg, "wrist_waterbomb")
    ring = waterbomb_ring(26.0, p)
    for n in (3, 4):                                           # the template's panel geometry
        q = {**p, "panels": n, "taper_deg": 12.0}
        g, r = WristWaterbombCAD().geometry(q), waterbomb_ring(26.0, q)
        assert r["upper_mm"] == pytest.approx(g["bu"]) and r["apothem_mm"] == pytest.approx((g["rb"] + g["rt"]) / 2)
    k, src = cal.passive_wrist_stiffness("wrist_waterbomb", p)
    assert src == "law:wrist_waterbomb"
    assert k == pytest.approx(ring["axial_n_per_mm"] * ring["apothem_mm"] ** 2 / 2)
    assert 700 < k < 850                                       # 779 N mm/rad at the defaults
    # same order as the source's onset slope (20 N at strain 0.1 of 32.5 mm: 6.15 N/mm)
    assert 0.5 < ring["axial_n_per_mm"] / (20.0 / 3.25) < 1.0
    # monotone in panel count, crease and facet thickness; softer with protrusion
    kp = [cal.passive_wrist_stiffness("wrist_waterbomb", {**p, "panels": n})[0] for n in (3, 4)]
    assert kp[1] > kp[0]
    kc = [cal.passive_wrist_stiffness("wrist_waterbomb", {**p, "crease_mm": c})[0] for c in (0.4, 0.54, 0.8, 1.1)]
    assert all(b > a for a, b in itertools.pairwise(kc))
    kf = [cal.passive_wrist_stiffness("wrist_waterbomb", {**p, "facet_mm": f})[0] for f in (1.2, 1.5, 2.0)]
    assert all(b > a for a, b in itertools.pairwise(kf))
    kd = [cal.passive_wrist_stiffness("wrist_waterbomb", {**p, "protrusion_mm": d})[0] for d in (2.0, 3.0, 4.5)]
    assert all(b < a for a, b in itertools.pairwise(kd))
    assert _scaled(cal, "wrist_waterbomb", 2.0).passive_wrist_stiffness("wrist_waterbomb", p)[0] == pytest.approx(2 * k)


def test_waterbomb_plateau_law(cal):
    reg = load_registry()
    p = _defaults(reg, "wrist_waterbomb")
    assert cal.source_of("wrist_axial_force", "wrist_waterbomb", "plateau_law", "protrusion_exponent") == "default"
    # the reference module (the YAML defaults) keeps the 20 N of params.yaml; without p, no scaling
    assert cal.wrist_axial_law("wrist_waterbomb", p)["plateau_n"] == pytest.approx(20.0)
    assert cal.wrist_axial_law("wrist_waterbomb")["plateau_n"] == 20.0
    # the source's 15 N module (protrusion 2.25, taper 3) within 5 %
    assert cal.wrist_axial_law("wrist_waterbomb", {**p, "protrusion_mm": 2.25, "taper_deg": 3})["plateau_n"] == \
        pytest.approx(15.0, rel=0.05)

    def F(**kw):
        return cal.wrist_axial_law("wrist_waterbomb", {**p, **kw})["plateau_n"]

    assert F(panels=4) > F(panels=3)
    assert F(crease_mm=0.4) < F(crease_mm=0.54) < F(crease_mm=0.8)
    assert F(facet_mm=1.2) < F(facet_mm=1.5) < F(facet_mm=2.0)
    assert F(protrusion_mm=2.0) < F(protrusion_mm=4.5)


def test_passive_wrist_fallback_warns(cal):
    import copy

    from biogripper.compiler.mjcf.calibration import PASSIVE_WRIST_K_NMM

    c = CalibParams(copy.deepcopy(cal.data), cal.servo_data)
    del c.data["joint_stiffness_law"]["wrist_waterbomb"]
    with pytest.warns(UserWarning, match="placeholder"):
        assert c.passive_wrist_stiffness("wrist_waterbomb", {}) == (PASSIVE_WRIST_K_NMM, "placeholder")
