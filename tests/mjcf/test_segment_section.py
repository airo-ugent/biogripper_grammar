"""The MJCF segment box takes the segment's built section (`effective.built_section_mm`, 2026-10-26,
docs/decisions/2026-10-26-finray-dxl-archive-rerun.md): the same value as the tip of a last
segment, and the bounding section of the built parts (Y across, Z dorso-ventral)."""

import pytest

from biogripper.compiler.cad.base import load_cad
from biogripper.compiler.mjcf.build_mjcf import seg_dims
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.effective import built_section_mm, section_mm
from biogripper.grammar.schema import Brick


@pytest.fixture(scope="module")
def reg():
    return load_registry()


def _p(reg, fam, **kw):
    p = with_defaults(Brick(type=fam, params={}), reg[fam])
    p.update(kw)
    return p


CASES = [
    ("flexure", {}, (16.0, 16.0)),
    ("flexure", {"width_mm": 9.45}, (9.45, 9.45)),
    ("fin_ray", {}, (18.0, 25.0)),
    ("fin_ray", {"base_mm": 40.0}, (18.0, 40.0)),
    ("log_spiral", {"index": 0}, (18.0, 18.0)),
    ("log_spiral", {"start_mm": 6.0, "ratio": 0.8, "index": 3}, (6.0, 6.0)),
    ("dxl_joint", {}, (37.0, 38.9)),
    ("dxl_joint", {"servo": "xm430_w350", "horn": "offset", "pitch_mm": 55}, (56.2, 51.4)),
]


@pytest.mark.parametrize("fam,kw,want", CASES, ids=[f"{c[0]}-{i}" for i, c in enumerate(CASES)])
def test_seg_dims_takes_the_built_section(reg, fam, kw, want):
    p = _p(reg, fam, **kw)
    w, h = built_section_mm(fam, p, reg)
    assert (w, h) == pytest.approx(want, abs=0.01)
    _, W, H = seg_dims(fam, p, reg)
    assert (W * 1000, H * 1000) == pytest.approx(want, abs=0.01)
    # the template's distal section (the tip's) is the same value
    assert load_cad(reg[fam]).distal_section(p) == pytest.approx(want, abs=0.01)


def test_seg_dims_unchanged_for_parameter_sections(reg):
    for fam in ("vertebra", "rolling_contact", "jamming_string"):
        p = _p(reg, fam)
        _, W, H = seg_dims(fam, p, reg)
        w, h = section_mm(p)
        assert (W * 1000, H * 1000) == pytest.approx((w, h))


@pytest.mark.parametrize("fam,kw", [("flexure", {}), ("fin_ray", {}), ("dxl_joint", {}),
                                    ("dxl_joint", {"horn": "offset"})])
def test_built_section_is_the_bounding_section_of_the_parts(reg, fam, kw):
    """Measured on the built solids: the union of the parts' Y x Z extents."""
    p = _p(reg, fam, **kw)
    cad = load_cad(reg[fam])
    parts = [pt for _, pt in cad.parts(p)] if hasattr(cad, "parts") else [cad.build(p)]
    ys = [b for pt in parts for b in (pt.bounding_box().min.Y, pt.bounding_box().max.Y)]
    zs = [b for pt in parts for b in (pt.bounding_box().min.Z, pt.bounding_box().max.Z)]
    w, h = built_section_mm(fam, p, reg)
    assert max(ys) - min(ys) == pytest.approx(w, abs=0.05)
    assert max(zs) - min(zs) == pytest.approx(h, abs=0.05)


def test_fin_ray_law_reads_the_template_width(reg):
    cal = CalibParams.load()
    p = _p(reg, "fin_ray")
    k = cal.segment_stiffness("fin_ray", p)
    assert k == pytest.approx(cal.segment_stiffness("fin_ray", {**p, "width_mm": 18.0}))
    assert cal.segment_stiffness("fin_ray", {**p, "width_mm": 20.0}) == pytest.approx(k * 20 / 18)


def test_dxl_bench_box_and_cylinder_follow_the_fork(reg):
    import mujoco

    from biogripper.sim import bench as B

    cfg = B.load_bench_config()
    m = B.segment_model("dxl_joint", _p(reg, "dxl_joint"), reg, CalibParams.load(), cfg)
    g = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_GEOM, "f0_seg0_geom")
    assert m.geom_size[g][0] * 2000 == pytest.approx(38.9, abs=0.01)    # H, ventral-dorsal
    assert m.geom_size[g][1] * 2000 == pytest.approx(37.0, abs=0.01)    # W, across
    cyl = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, "bench_cyl")
    gc = cfg["groups"]["segments"]
    want = -(0.01945 + gc["cylinder_d_mm"] / 2000 + gc["cylinder_gap_mm"] / 1000)
    assert m.body_pos[cyl][0] == pytest.approx(want, abs=1e-6)
