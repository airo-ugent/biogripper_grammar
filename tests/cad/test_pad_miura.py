"""`pad_miura` (docs/decisions/2026-10-21-pad_miura-template.md): a TPU 95A body with a hinge
sheet, pedestals and keys, and 2 x rows PLA or PETG panels pressed on; separate parts, one solid
each, rows 2 to 4 from length_mm, panel_mm and acute_deg; mass from the shell-area model."""

import itertools
import math
import pathlib

import pytest
import trimesh

from biogripper.compiler.cad.base import DENSITY, export_part, load_cad
from biogripper.compiler.cad.tips import (
    MIURA_COLS,
    MIURA_KEY_X_MM,
    MIURA_MOUNT_MM,
    MIURA_ROWS_MAX,
    PadMiuraCAD,
    miura_rows,
)
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.effective import fill_fraction, parts_of
from biogripper.grammar.schema import Brick, Design
from biogripper.grammar.validate import _geometry_is_warning

REG = load_registry()
SPEC = REG["pad_miura"]
CAD = PadMiuraCAD()
TOL = 0.3
RANGES = {k: (s.min, s.max) for k, s in SPEC.params.items() if s.min is not None}
CORNERS = [dict(zip(RANGES, c, strict=True)) for c in itertools.product(*RANGES.values())]
# the check() clauses a corner may fail with (a combination limit, not a crash)
CLAUSES = ("panel row(s)", "narrows to", "of TPU pedestal", "no room for its")
FIX = pathlib.Path("tests/fixtures/vertebral_3finger.json")


def params(**over) -> dict:
    p = with_defaults(Brick(type="pad_miura"), SPEC)
    p.update(over)
    return p


def hard(p: dict) -> list[str]:
    return [m for m in CAD.check(p) if not _geometry_is_warning(m)]


def _parts_ok(p: dict) -> dict:
    parts = dict(CAD.parts(p))
    rows = miura_rows(p)["rows"]
    assert list(parts) == [""] + [f"panel{i}{j}" for i in range(rows) for j in range(MIURA_COLS)]
    for n, part in parts.items():
        assert part.is_valid and len(part.solids()) == 1 and part.volume > 1.0, n
    bb = CAD.build(p).bounding_box().size
    W = CAD.geometry(p)["W"]
    assert W >= p.get("width_mm", 16.0)
    want = (p["length_mm"], W, p.get("height_mm", 10.0))
    for got, w, axis in zip((bb.X, bb.Y, bb.Z), want, "XYZ", strict=True):
        assert abs(got - w) < TOL, (axis, got, w, p)
    return parts


def test_yaml_is_the_curators_stub_with_a_template():
    # retired 2026-11-14 (no biological source, docs/decisions/2026-11-14-retire-waterbomb-miura.md):
    # status unavailable with its reason; the template stays so old design_ids compile
    assert SPEC.status == "unavailable" and SPEC.cad == "biogripper.compiler.cad.tips:PadMiuraCAD"
    assert "no biological source" in SPEC.model_extra["reason"]
    assert set(SPEC.params) == {"length_mm", "panel_mm", "acute_deg", "panel_t_mm", "hinge_mm",
                                "hinge_t_mm", "relief_mm", "material"}
    assert RANGES == {"length_mm": (20.0, 50.0), "panel_mm": (8.0, 18.0), "acute_deg": (35, 55),
                      "panel_t_mm": (1.6, 3.0), "hinge_mm": (0.8, 1.6), "hinge_t_mm": (0.4, 1.0),
                      "relief_mm": (0.0, 1.2)}
    assert SPEC.params["material"].enum == ["pla", "petg"]
    assert "blk_rough_face_miura_pinch_panels" in SPEC.sources
    assert isinstance(load_cad(SPEC), PadMiuraCAD)


def test_defaults_build_nine_parts_by_material():
    p = params()
    assert CAD.check(p) == []
    parts = _parts_ok(p)
    assert len(parts) == 9 == parts_of("pad_miura", p)
    mats = CAD.part_materials(p)
    assert set(mats) == set(parts)
    assert mats[""] == "tpu95a" and {mats[n] for n in parts if n} == {"pla"}
    assert {v for n, v in CAD.part_materials(params(material="petg")).items() if n} == {"petg"}
    assert set(CAD.part_orientations(p).values()) == {"flat"}
    with pytest.raises(ValueError):
        CAD.parts(params(material="tpu95a"))


def test_defaults_geometry_and_stops():
    g = CAD.geometry(params())
    assert g["rows"] == 4 and g["pitch"] == pytest.approx(12 * math.sin(math.radians(40)))
    assert g["amp"] == pytest.approx(12 * math.cos(math.radians(40)))
    assert g["mount"] == pytest.approx(36 - 4 * g["pitch"])
    assert g["ped"] == pytest.approx(10 - 0.4 - 2.4 - 0.6)
    # stops: crease gap closing at the panel tops (concave) and the pedestal feet (convex)
    zm = g["zs1"] - 0.3
    assert g["stop_concave_deg"] == pytest.approx(math.degrees(2 * math.atan(0.6 / (g["zp1"] - zm))))
    assert g["stop_convex_deg"] == pytest.approx(math.degrees(2 * math.atan(0.6 / (zm + 5))))
    assert 24 < g["stop_concave_deg"] < 26 and 9 < g["stop_convex_deg"] < 11
    assert len(g["keys"]) == len(g["panels"]) == 8


@pytest.mark.parametrize("k", range(len(CORNERS)))
def test_every_range_corner_builds_or_names_its_clause(k):
    assert len(CORNERS) == 2 ** 7
    p = params(**CORNERS[k])
    errs = hard(p)
    assert all(any(c in e for c in CLAUSES) for e in errs), errs
    if not errs:
        _parts_ok(p)


@pytest.mark.parametrize("over", [{}, {"material": "petg", "relief_mm": 0.0},
                                  {k: v[0] for k, v in RANGES.items()} | {"length_mm": 30.0},
                                  {k: v[1] for k, v in RANGES.items()} | {"acute_deg": 55}])
def test_parts_are_watertight(over, tmp_path):
    p = params(**over)
    assert not hard(p), hard(p)
    for n, part in CAD.parts(p):
        stl, _ = export_part(part, f"miura_{n or 'body'}", tmp_path)
        assert trimesh.load(stl).is_watertight, n


def test_row_count_rule():
    for L, a, gam, g in [(20, 8, 55, 1.2), (36, 12, 40, 1.2), (50, 18, 55, 0.8), (50, 8, 35, 1.6),
                         (20, 18, 35, 1.2), (24, 14, 50, 1.6)]:
        p = params(length_mm=L, panel_mm=a, acute_deg=gam, hinge_mm=g)
        pitch = a * math.sin(math.radians(gam))
        fit = math.floor((L - MIURA_MOUNT_MM - g / 2) / pitch)
        r = miura_rows(p)
        assert r["fit"] == fit and r["rows"] == min(fit, MIURA_ROWS_MAX), (L, a, gam)
        msgs = CAD.check(p)
        if fit < 2:
            assert any("panel row(s)" in m for m in msgs) and hard(p)
        elif fit > MIURA_ROWS_MAX:
            assert any("reduced to fit" in m for m in msgs) and not hard(p)
            assert CAD.geometry(p)["mount"] == pytest.approx(L - MIURA_ROWS_MAX * pitch)
        assert parts_of("pad_miura", p) == 1 + 2 * r["rows"]
    # a one-row face still builds (the validator rejects it): body and two panels
    p = params(length_mm=20, panel_mm=18, acute_deg=35)
    assert miura_rows(p)["rows"] == 1 and len(CAD.parts(p)) == 3


def test_section_clauses():
    # a low section leaves no pedestal (error); a wide zigzag in a narrow section grows the pad
    assert any("pedestal" in m for m in hard(params(height_mm=6.0, relief_mm=1.2, panel_t_mm=3.0)))
    wide = params(panel_mm=18, acute_deg=35)
    assert not hard(wide) and any("pad grown to" in m for m in CAD.check(wide))
    need = CAD.need_width(wide)
    assert 16.0 < need < 24.0 and CAD.geometry(wide)["W"] == pytest.approx(need)
    assert CAD.check(params(panel_mm=18, acute_deg=35, width_mm=24.0)) == []
    # a 7 mm last section (the tapered fixture's): grown, every panel keyed
    narrow = params(width_mm=7.0)
    g = CAD.geometry(narrow)
    assert not hard(narrow) and g["W"] > 7.0 and len(g["keys"]) == len(g["panels"]) == 8
    _parts_ok(narrow)
    assert CAD.pin_holes(narrow)["W"] == pytest.approx(g["W"])
    # the layout rule itself still names a panel end too narrow for an imposed width
    assert any("narrows to" in m for m in CAD._layout(wide, 16.0)["messages"])


def test_keys_fit_their_slots_line_to_line():
    p = params()
    g = CAD.geometry(p)
    body = CAD.body(p, g)
    for n, (xk, yk, ky, kx) in g["keys"].items():
        panel = CAD.panel(p, n, g)
        # the key fills the slot: the two parts do not overlap and the key top is flush
        assert (panel & body).volume == pytest.approx(0.0, abs=1e-3), n
        assert ky >= 1.6 and kx == MIURA_KEY_X_MM == 1.2
    bb = body.bounding_box()
    assert bb.max.Z == pytest.approx(5.0)          # mount block on the contact plane
    assert g["zp1"] == pytest.approx(5.0 - 0.4)    # keys end at the panel plate top


def test_channel_and_pin_stay_in_the_mount_block():
    p = params()
    g = CAD.geometry(p)
    port = CAD.channel_ports(p)[0]
    assert port["name"] == "tendon_in" and port["blind_mm"] == pytest.approx(g["mount"] - 0.6 - 0.8)
    assert CAD.pin_holes(p)["pins"] == [[2.2, -10 + 2.2]]
    assert g["mount"] - g["g"] / 2 >= MIURA_MOUNT_MM


def test_mass_follows_the_shell_area_model(tmp_path):
    """compile.json masses are the shell-area model of each part's own volume, area and
    material; at the defaults on a 16 x 10 mm section the tip weighs about 5.2 g."""
    from biogripper.compiler.cad.assemble import compile_design
    from biogripper.grammar.effective import part_count

    p = params()
    total = 0.0
    for n, part in CAD.parts(p):
        mat = CAD.part_materials(p)[n]
        f = fill_fraction(mat, {}, volume_mm3=part.volume, area_mm2=part.area)
        total += part.volume * f * DENSITY[mat]
    assert 4.5 < total < 6.0, total
    d = Design.model_validate_json(FIX.read_text())
    for f in d.fingers:
        f.tip = Brick(type="pad_miura")
    res = compile_design(d, REG, root=tmp_path, finger=0)
    assert res.missing == []
    tip = [r for r in res.parts if r.name.startswith("f0_tip")]
    assert tip[0].name == "f0_tip" and len(tip) == parts_of("pad_miura", p)
    assert {r.material for r in tip if r.name != "f0_tip"} == {"pla"}
    # the same parts from the compiler's tip context (the fixture's last section), CAD area
    from biogripper.grammar.effective import brick_contexts

    ctx = brick_contexts(d, REG, antagonists=False)[id(d.fingers[0].tip)]
    want = dict(CAD.parts(ctx))
    for r in tip:
        part = want[r.name.removeprefix("f0_tip").removeprefix("_")]
        f = fill_fraction(r.material, {}, volume_mm3=part.volume, area_mm2=part.area)
        assert r.mass_g == pytest.approx(part.volume * f * DENSITY[r.material], abs=1e-3), r.name
    assert part_count(d, REG, finger=0) == len(res.parts)


# the bench's quick DfM (critics.dfm.min_thickness, 5th percentile of 100 inward rays, the STL
# tolerances of sim.bench.cad_part) on the bench section and the validator's default section
# (2026-10-21 addendum: 1.2 mm key walls and ridges, blunted acute corners)
SECTIONS = {"bench": (16.0, 10.0), "validator": (18.0, 20.0)}
WALL_MARGIN_MM = 0.1


def _thickness(part, samples: int = 100, seeds=(0, 1)) -> float:
    import tempfile

    from build123d import export_stl

    from biogripper.critics.dfm import min_thickness

    with tempfile.TemporaryDirectory() as td:
        fn = str(pathlib.Path(td) / "part.stl")
        export_stl(part, fn, tolerance=0.05, angular_tolerance=0.3)
        mesh = trimesh.load(fn, force="mesh")
    return min(min_thickness(mesh, samples, seed=s) for s in seeds)


@pytest.mark.parametrize("section", SECTIONS)
@pytest.mark.parametrize("k", range(-1, len(CORNERS)))
def test_sampled_wall_thickness_clears_the_floor(k, section):
    W, H = SECTIONS[section]
    p = params(**(CORNERS[k] if k >= 0 else {}), width_mm=W, height_mm=H, channel_mm=1.5)
    if hard(p):
        return
    floors = SPEC.printability["min_wall_mm"]
    mats = CAD.part_materials(p)
    for n, part in CAD.parts(p):
        t = _thickness(part)
        floor = float(floors[mats[n]])
        if n:   # PLA or PETG panel: clear of the 0.8 mm floor by the margin
            assert t >= floor + WALL_MARGIN_MM, (n, t, p)
        else:   # TPU body: the hinge sheet is the thinnest wall, at or above the 0.4 mm floor
            assert t >= min(p["hinge_t_mm"], 0.6) - 0.02 and t >= floor - 0.02, (t, p)
            if k < 0 and section == "bench":
                assert t == pytest.approx(0.6, abs=0.02)


def test_short_panel_narrows_its_key_and_ridges_are_square_ended():
    # panel_mm 8 at 35 deg with 1.6 mm creases: 2.99 mm between the straight creases holds a
    # 0.99 mm key with 1.0 mm walls; the defaults keep 1.2 mm keys with 1.2 mm walls
    from biogripper.compiler.cad.tips import (
        MIURA_KEY_WALL_MIN_MM,
        MIURA_KEY_WALL_MM,
        MIURA_RIDGE_LEN_MIN_MM,
        MIURA_RIDGE_W_MM,
    )

    p = params(length_mm=36.0, panel_mm=8.0, acute_deg=35, hinge_mm=1.6)
    g = CAD.geometry(p)
    assert not hard(p)
    for n, (_, _, _, kx) in g["keys"].items():
        xs = [x for x, _ in g["panels"][n]]
        room = max(xs) - min(xs)
        if room < MIURA_KEY_X_MM + 2 * MIURA_KEY_WALL_MM:
            assert kx == pytest.approx(room - 2 * MIURA_KEY_WALL_MIN_MM) and kx >= 0.8
        else:
            assert kx == MIURA_KEY_X_MM
    assert min(k[3] for k in g["keys"].values()) == pytest.approx(8 * math.sin(math.radians(35)) - 1.6 - 2.0)
    assert MIURA_KEY_WALL_MM == MIURA_RIDGE_W_MM == 1.2
    gd = CAD.geometry(params())
    assert {k[3] for k in gd["keys"].values()} == {MIURA_KEY_X_MM}
    for n in gd["panels"]:
        rs = CAD.ridges(gd, n)
        assert rs and all(y1 - y0 >= MIURA_RIDGE_LEN_MIN_MM - 1e-9 for _, y0, y1 in rs)
        xk, yk, ky, _ = gd["keys"][n]
        # no ridge over the key slot
        assert not [r for r in rs if abs(r[0] - xk) < 1e-9 and r[1] < yk + ky / 2 and r[2] > yk - ky / 2]
