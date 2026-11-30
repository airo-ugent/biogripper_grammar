import itertools
import json
import pathlib

import pytest

from biogripper.compiler.cad.assemble import compile_design
from biogripper.compiler.cad.base import out_root_for
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.schema import Design

FIX = pathlib.Path("tests/fixtures/vertebral_3finger.json")
# the palm diameter that holds the fixture's real roots (74 mm in the JSON; see
# tests/grammar/test_validate.py and docs/decisions/2026-10-20-parameter-ranges.md)
PALM_FIT_D = 78


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def compiled(tmp_path_factory, reg):
    d = Design.model_validate_json(FIX.read_text())
    root = tmp_path_factory.mktemp("compile")
    return d, root, compile_design(d, reg, root=root)


def test_compile_fixture_writes_parts(compiled):
    _, _, res = compiled
    assert res.parts and all(pathlib.Path(p.stl).exists() for p in res.parts)
    assert all(pathlib.Path(p.step).exists() for p in res.parts)
    assert res.mass_g > 0 and res.inserts >= 4 and res.restricted is False


def test_compile_json_and_bom(compiled):
    d, root, res = compiled
    data = json.loads((root / d.design_id / "compile.json").read_text())
    assert data["design_id"] == d.design_id and len(data["parts"]) == len(res.parts)
    servos = [b for b in res.bom if b["part"].endswith("_servo0")]
    assert len(servos) == 3 and all(b["mass_g"] == 18 for b in servos)
    inserts = next(b for b in res.bom if b["part"] == "heat_set_insert_m3")
    assert inserts["qty"] == res.inserts


def test_full_fixture_compiles_without_missing_bricks(compiled):
    _, _, res = compiled
    assert res.missing == []
    segs = [p for p in res.parts if "_seg" in p.name]
    assert len(segs) == 33 and all(p.brick == "vertebra" for p in segs)
    names = {p.name for p in res.parts}
    assert {"mount", "hub"} <= names
    for i in range(3):
        assert {f"f{i}_root", f"f{i}_tip", f"f{i}_return", f"f{i}_spool0", f"f{i}_loops"} <= names
    # 15 per finger plus its link-loop sheet (docs/decisions/2026-10-16-chain-joint-links.md)
    assert len(res.parts) == 2 + 3 * 16
    # palm: 4 mount inserts and 2 per finger root; roots and spools carry none
    assert res.inserts == 10


def test_full_fixture_every_part_watertight(compiled, reg):
    from biogripper.critics.dfm import dfm_raw

    d, root, _ = compiled
    data = json.loads((root / d.design_id / "compile.json").read_text())
    raw = dfm_raw(data, {"status": "unavailable", "reason": "not sliced in this test"}, reg,
                  samples=50)
    assert len(raw["parts"]) == len(data["parts"])
    assert not any("error" in p for p in raw["parts"])
    assert all(p["watertight"] for p in raw["parts"])


def test_fixture_validates_without_errors(reg):
    from biogripper.grammar.validate import validate

    d = Design.model_validate_json(FIX.read_text())
    d.hub.params["diameter_mm"] = PALM_FIT_D
    r = validate(d, reg)
    assert r.ok, r.errors


def test_taper_rule_scales_unset_sections_only(reg):
    from biogripper.compiler.cad.assemble import segment_params

    d = Design.model_validate_json(FIX.read_text())
    f = d.fingers[0]
    f.taper.params["ratio"] = 0.9
    f.segments[3].params.pop("width_mm")
    sp = segment_params(f, reg)
    default_w = reg["vertebra"].params["width_mm"].default
    assert sp[3]["width_mm"] == pytest.approx(default_w * 0.9 ** 3)   # from the ratio
    assert sp[3]["height_mm"] == f.segments[3].params["height_mm"]      # explicit wins
    assert [p["pitch_mm"] for p in sp] == [s.params["pitch_mm"] for s in f.segments]


def test_locks_put_boss_and_recess_on_the_right_segments(compiled):
    # fixture locks after segments 0 to 4: seg00 boss only, seg01..04 both, seg05 recess only
    _, _, res = compiled
    vol = {p.name: p.volume_mm3 for p in res.parts}
    assert vol["f0_seg00"] > 0 and vol["f0_seg05"] > 0
    import trimesh
    seg00 = trimesh.load(next(p.stl for p in res.parts if p.name == "f0_seg00"))
    seg06 = trimesh.load(next(p.stl for p in res.parts if p.name == "f0_seg06"))
    assert seg00.extents[0] > 13.6 + 0.3          # boss protrudes
    assert abs(seg06.extents[0] - 6.0) < 0.3      # pitch 6, no lock after segment 5


def test_channel_ports_meet(compiled):
    d, root, _ = compiled
    ch = json.loads((root / d.design_id / "channels.json").read_text())
    segs = ch["fingers"][0]["segments"]
    ports = [p for s in segs for p in s["ports"]]
    assert len(segs) == 11 and len(ports) == 22
    for a, b in itertools.pairwise(segs):
        out = next(p for p in a["ports"] if p["name"] == "tendon_out")["point"]
        inn = next(p for p in b["ports"] if p["name"] == "tendon_in")["point"]
        assert max(abs(x - y) for x, y in zip(out, inn)) < 0.3


def test_dfm_reads_the_compile_json_dump(compiled, reg):
    from biogripper.critics.dfm import dfm_raw, dfm_report

    d, root, _ = compiled
    data = json.loads((root / d.design_id / "compile.json").read_text())
    data["parts"] = [p for p in data["parts"] if p["name"].startswith("f0_seg")]
    raw = dfm_raw(data, {"status": "unavailable", "reason": "not sliced in this test"}, reg,
                  samples=100)
    assert len(raw["parts"]) == 11 and not any("error" in p for p in raw["parts"])
    assert all(p["watertight"] for p in raw["parts"])
    assert dfm_report(raw)["status"] in {"pass", "warn", "fail"}


def test_single_finger_compile(tmp_path, reg):
    d = Design.model_validate_json(FIX.read_text())
    res = compile_design(d, reg, root=tmp_path, finger=1)
    names = {p.name for p in res.parts} | {m.split(":")[0] for m in res.missing}
    assert all(n.startswith("f1_") for n in names) and "f1_root" in names
    assert res.missing == []
    assert res.inserts == 2                       # the root's two inserts in the palm


def _flagged(reg, family: str) -> dict:
    """A copy of the registry in which brick `family` is `restricted: true`."""
    return {**reg, family: reg[family].model_copy(update={"restricted": True})}


def test_restricted_design_goes_to_restricted_out(reg):
    d = Design.model_validate_json(FIX.read_text())
    seg = d.fingers[0].segments[0].type
    root = out_root_for(d, _flagged(reg, seg))
    assert str(root).startswith("assets/restricted/out/")


def test_restricted_design_refuses_outside_root(tmp_path, reg):
    d = Design.model_validate_json(FIX.read_text())
    with pytest.raises(ValueError):
        out_root_for(d, _flagged(reg, d.fingers[0].segments[0].type), tmp_path)


def test_cli_compile_writes_compile_json(tmp_path):
    from typer.testing import CliRunner

    from biogripper.cli import app

    r = CliRunner().invoke(app, ["compile", str(FIX), "--root", str(tmp_path), "--finger", "2"])
    assert r.exit_code == 0, r.output
    d = Design.model_validate_json(FIX.read_text())
    data = json.loads((tmp_path / d.design_id / "compile.json").read_text())
    assert len(data["parts"]) == 16 and data["missing"] == []   # root, 11 segments, tip,
    # return strip, spool, link-loop sheet
    keys = {"name", "stl", "step", "material", "volume_mm3", "mass_g", "restricted", "orientation"}
    assert keys <= set(data["parts"][0])


def test_wrist_is_not_restricted_but_its_family_counts(reg):
    from biogripper.compiler.cad.base import brick_types, is_restricted
    from biogripper.grammar.schema import Brick

    d = Design.model_validate_json(FIX.read_text())
    assert not is_restricted(d, reg)
    d.wrist = Brick(type="wrist", params={"family": "vertebra"})
    # the family is what counts
    assert not is_restricted(d, reg)
    r = _flagged(reg, "fin_ray")
    assert not is_restricted(d, r)
    d.wrist = Brick(type="wrist", params={"family": "fin_ray"})
    assert is_restricted(d, r)
    assert "fin_ray" in brick_types(d)
    assert str(out_root_for(d, r)).startswith("assets/restricted/out/")


def test_validator_budget_counts_like_the_compiler(compiled, reg):
    # one rule for inserts and printed parts (biogripper.grammar.effective): spools carry no
    # inserts, the finger-root inserts sit in the palm; servos are BOM items, not parts
    from biogripper.grammar.validate import validate

    d, _, res = compiled
    r = validate(d, reg)
    assert r.insert_count == res.inserts == 4 + 3 * 2
    assert r.part_count == len(res.parts)


@pytest.mark.parametrize("brick,params", [
    ("jamming_string", {"bead_count": 5}),
    ("jamming_string", {"bead_count": 5, "collar": "tpu"}),            # 2026-10-20: 4 collars
    ("jamming_string", {"bead_mm": 4.0, "pitch_mm": 4.0, "collar": "tpu"}),   # no room: none built
    ("ratchet", {}),
    ("ratchet", {"release": "cable_pawl"}),
    ("pad_tread", {}),
    ("pad_core", {}),
    ("wrist", {"segments": 3}),
    ("dxl_joint", {"horn": "axial"}),
    ("dxl_joint", {"horn": "offset", "pitch_mm": 45}),
    ("dxl_wrist", {"axis": "roll"}),
    ("dxl_wrist", {"axis": "flex"}),
    ("vertebra", {}),
    ("spool", {}),
    ("tip_nail_scoop", {}),
    ("tip_nail_scoop", {"yield_deg": 20}),
    ("tip_bistable", {}),                                    # 2026-10-21: frame none, one part
    ("tip_bistable", {"frame": "petg"}),                     # frame and leaf
    ("pad_miura", {}),                                       # 2026-10-21: body + 2 x 4 panels
    ("pad_miura", {"length_mm": 20.0, "panel_mm": 8.0, "acute_deg": 55}),   # 2 rows
    ("pad_miura", {"length_mm": 50.0, "panel_mm": 8.0, "acute_deg": 35}),   # 9 fit, 4 built
    ("wrist_cross_flexure", {"axes": 1}),
    ("wrist_cross_flexure", {"axes": 2}),
    ("wrist_waterbomb", {}),
    ("rolling_contact", {}),
    ("wrist_buckle_ring", {}),
    ("pad_microspine", {}),
])
def test_part_count_rule_matches_the_templates(reg, brick, params):
    # the validator's per-brick part count (no CAD) against the template's `parts()`
    from biogripper.compiler.cad.base import load_cad
    from biogripper.grammar.bricks import with_defaults
    from biogripper.grammar.effective import parts_of
    from biogripper.grammar.schema import Brick

    p = with_defaults(Brick(type=brick, params=params), reg[brick])
    cad = load_cad(reg[brick])
    n = len(cad.parts(p)) if hasattr(cad, "parts") else 1
    assert parts_of(brick, p) == n


def test_nail_scoop_tip_compiles_as_two_materials(tmp_path, reg):
    # finger 0 with the nail tip: pad f0_tip in tpu95a, nail f0_tip_nail in the nail material;
    # the validator's part count follows the compiler
    from biogripper.compiler.cad.assemble import compile_design
    from biogripper.critics.dfm import dfm_raw
    from biogripper.grammar.schema import Brick
    from biogripper.grammar.validate import validate

    d = Design.model_validate_json(FIX.read_text())
    d.hub.params["diameter_mm"] = PALM_FIT_D
    for f in d.fingers:
        f.tip = Brick(type="tip_nail_scoop", params={"material": "pla"})
    res = compile_design(d, reg, root=tmp_path, finger=0)
    assert res.missing == []
    parts = {p.name: p for p in res.parts}
    assert parts["f0_tip"].material == "tpu95a" and parts["f0_tip_nail"].material == "pla"
    assert {parts["f0_tip"].orientation, parts["f0_tip_nail"].orientation} == {"edge_flat"}
    from biogripper.grammar.effective import part_count

    assert part_count(d, reg, finger=0) == len(res.parts)
    r = validate(d, reg)
    assert r.part_count == part_count(d, reg)
    assert not [e for e in r.errors if "brick_geometry" in e]
    data = json.loads((tmp_path / d.design_id / "compile.json").read_text())
    data["parts"] = [p for p in data["parts"] if p["name"].startswith("f0_tip")]
    raw = dfm_raw(data, {"status": "unavailable", "reason": "not sliced in this test"}, reg,
                  samples=50)
    assert all(p["watertight"] for p in raw["parts"]) and len(raw["parts"]) == 2


def test_compiled_parts_carry_the_template_orientations(tmp_path, compiled, reg):
    # docs/decisions/2026-10-14-per-part-orientations.md: `part_orientations` reaches
    # `PartRecord.orientation`, and every part passes the overhang limit at it
    from biogripper.critics.dfm import MAX_OVERHANG_FRACTION, dfm_raw, orient_up
    from biogripper.grammar.schema import Brick

    _, _, fixture = compiled                      # palm with the bay (three spool tendons)
    hub = next(p for p in fixture.parts if p.name == "hub")
    assert hub.orientation == "flange_up"
    d = Design.model_validate_json(FIX.read_text())
    d.wrist = Brick(type="dxl_wrist")
    d.fingers = d.fingers[:1]
    d.fingers[0].segments = [Brick(type="dxl_joint"),
                             Brick(type="dxl_joint", params={"horn": "offset", "pitch_mm": 45})]
    d.fingers[0].locks = []
    res = compile_design(d, reg, root=tmp_path)
    assert res.missing == []
    got = {p.name: p.orientation for p in res.parts}
    assert {k: v for k, v in got.items() if k.startswith(("wrist", "f0_seg", "hub"))} == {
        "wrist_housing": "wrist_axis_vertical", "wrist_output": "wrist_axis_reversed",
        "hub": "flange_up",
        "f0_seg00_housing": "flat", "f0_seg00_fork": "distal_down",
        "f0_seg01_housing": "flat", "f0_seg01_fork": "distal_down",
        "f0_seg01_crank": "pin_axis_vertical", "f0_seg01_link": "pin_axis_vertical"}
    assert all(orient_up(o) is not None for o in got.values())
    data = json.loads((tmp_path / d.design_id / "compile.json").read_text())
    data["parts"] = [p for p in data["parts"] if p["name"].startswith(("wrist", "f0_seg", "hub"))]
    raw = dfm_raw(data, {"status": "unavailable", "reason": "not sliced in this test"}, reg,
                  samples=50)
    for row in raw["parts"]:
        assert row["orientation"] == got[row["part"]]
        # the hub prints flange up, its root pocket ceiling down: with the dxl_joint root at the
        # housing's 38.9 mm (2026-10-27, docs/decisions/2026-10-27-root-height-built-section.md)
        # the 39.5 x 18.6 mm pocket gives 0.105, under the DfM limit MAX_OVERHANG_FRACTION (0.25)
        bound = MAX_OVERHANG_FRACTION if row["part"] == "hub" else 0.1
        assert "error" not in row and row["overhang_fraction"] < bound, (row["part"],
                                                                      row["overhang_fraction"])


@pytest.mark.parametrize("wrist", ["wrist_cross_flexure", "wrist_waterbomb"])
def test_passive_wrist_compiles_with_its_own_materials(tmp_path, reg, wrist):
    # docs/decisions/2026-10-14-passive-wrist-templates.md: rigid disks and soft or flexing
    # parts are separate parts with their own material, mass and print orientation
    from biogripper.compiler.cad.assemble import compile_design
    from biogripper.critics.dfm import dfm_raw
    from biogripper.grammar.schema import Brick
    from biogripper.grammar.validate import validate

    d = Design.model_validate_json(FIX.read_text())
    d.wrist = Brick(type=wrist)
    d.fingers = d.fingers[:1]
    res = compile_design(d, reg, root=tmp_path)
    assert res.missing == []
    w = {p.name: p for p in res.parts if p.brick == wrist}
    disks = [n for n in w if n.startswith("wrist_disk")]
    soft = [n for n in w if not n.startswith("wrist_disk")]
    assert len(disks) == (3 if wrist == "wrist_cross_flexure" else 2) and soft
    assert {w[n].material for n in disks} == {"petg"}
    assert {w[n].material for n in soft} == ({"petg"} if wrist == "wrist_cross_flexure"
                                             else {"tpu95a"})
    assert all(w[n].orientation.startswith("wrist_axis_") for n in disks)
    hw = [b for b in res.bom if b["part"] in ("wrist_foot_screw", "wrist_pin")]
    assert len(hw) == 1 and hw[0]["qty"] == 8
    r = validate(d, reg)
    assert r.part_count == len(res.parts) and r.insert_count == res.inserts
    data = json.loads((tmp_path / d.design_id / "compile.json").read_text())
    raw = dfm_raw(data, {"status": "unavailable", "reason": "not sliced in this test"}, reg,
                  samples=50)
    rows = {row["part"]: row for row in raw["parts"]}
    for n in w:                         # watertight, and printable at the part's orientation
        assert "error" not in rows[n] and rows[n]["watertight"], n
        assert rows[n]["overhang_fraction"] < 0.25, (n, rows[n]["overhang_fraction"])


# ---- the compiler runs the templates' check() as the validator does (2026-10-20)

def test_compile_and_validate_agree_on_the_palm(compiled, reg):
    from biogripper.grammar.validate import validate

    d, _, res = compiled
    r = validate(d, reg)
    assert res.geometry == [e for e in r.errors if "brick_geometry" in e]
    # the fixture's roots sit on its 74 mm disc by the exact reach (36.5 mm; the bound said
    # 38.3 mm until 2026-10-21, docs/decisions/2026-10-21-palm-deep-roots.md)
    assert res.geometry == []
    assert any("one XL330 bay for 3 spool tendons" in w for w in res.geometry_warnings)


def _small(reg, n_seg=2):
    d = Design.model_validate_json(FIX.read_text())
    d.hub.params["diameter_mm"] = PALM_FIT_D
    for f in d.fingers:
        f.segments = f.segments[:n_seg]
        f.locks = [lk for lk in f.locks if lk.after < n_seg - 1]
    return d


def test_three_spools_on_one_bay_fail_compile_and_validate_alike(tmp_path, reg, monkeypatch):
    from typer.testing import CliRunner

    from biogripper.cli import app
    from biogripper.grammar import validate as V

    d = _small(reg)
    assert compile_design(d, reg, root=tmp_path / "a").geometry == []
    monkeypatch.setattr(V, "SPOOL_BAY_IS_ERROR", True)
    r = V.validate(d, reg)
    res = compile_design(d, reg, root=tmp_path / "b")
    msg = ("hub: brick_geometry: palm: one XL330 bay for 3 spool tendons; couple the tendons "
           "(P5 nylon coupler) or move the servos to a servo hub (Task 26)")
    assert res.geometry == [msg] and [e for e in r.errors if "brick_geometry" in e] == [msg]
    p = tmp_path / "d.json"; p.write_text(d.model_dump_json())
    out = CliRunner().invoke(app, ["compile", str(p), "--root", str(tmp_path / "c")])
    assert out.exit_code == 3 and "palm: one XL330 bay" in out.output


def test_first_finger_compiles_without_geometry_errors(tmp_path, reg):
    d = Design.model_validate_json(
        pathlib.Path("tests/fixtures/first_finger_cfd08e0de7ef.json").read_text())
    res = compile_design(d, reg, root=tmp_path, finger=0)
    assert res.missing == [] and res.geometry == [], res.geometry
