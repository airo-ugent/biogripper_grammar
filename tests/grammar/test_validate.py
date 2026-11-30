import copy
import json
import pathlib

import numpy as np

from biogripper.grammar.bricks import load_registry
from biogripper.grammar.rules import derive
from biogripper.grammar.schema import Brick, Design, Provenance
from biogripper.grammar.validate import validate

RAW = json.loads(pathlib.Path("tests/fixtures/vertebral_3finger.json").read_text())
# The shared fixture tapers to 4.5 and 4 mm pitches, which the vertebra template's check flags
# (no flexion moment arm); the variant with 5 mm distal pitches is geometrically sound.
FIX = copy.deepcopy(RAW)
for _f in FIX["fingers"]:
    for _s in _f["segments"][9:]:
        _s["params"]["pitch_mm"] = 5.0
# The palm is checked with the real roots since 2026-10-20: the fixture's 24.5 mm deep roots at
# 40 mm spacing reach r = 38.3 mm, past its 74 mm disc; 78 mm holds them (the JSON keeps 74 mm,
# the MJCF and sim tests size the palm from it; docs/decisions/2026-10-20-parameter-ranges.md).
FIX["hub"]["params"]["diameter_mm"] = 78


def test_fixture_valid():
    r = validate(Design.model_validate(FIX), load_registry()); assert r.ok, r.errors
    assert 0 < r.mass_estimate_g < r.mass_total_g and r.part_count <= 60 and r.insert_count <= 24


def test_raw_fixture_fails_at_most_on_brick_geometry():
    # tolerant: passes before and after the Task 12 fixture fix of the distal pitches
    r = validate(Design.model_validate(RAW), load_registry())
    assert all("brick_geometry" in e for e in r.errors), r.errors
    assert validate(Design.model_validate(RAW), load_registry(), geometry=False).ok


def test_brick_geometry_rejects_vertebra_without_moment_arm():
    d = Design.model_validate(FIX); d.fingers[0].segments[10].params["pitch_mm"] = 4.0
    r = validate(d, load_registry())
    assert not r.ok and any("finger 0 segment 10: brick_geometry" in e and "joint axis" in e for e in r.errors)


def test_brick_geometry_checks_segments_as_the_compiler_builds_them():
    # segments 6 to 10 keep the default `joint: half_round_lock` but carry no lock entry: the
    # compiler builds them without boss or recess, so the check must not ask for a boss
    d = Design.model_validate(FIX)
    for f in d.fingers:
        for s in f.segments[6:]:
            s.params.pop("joint", None)
    r = validate(d, load_registry())
    assert r.ok, r.errors
    # a lock entry after segment 9 puts the boss back on segment 9 (9 mm wide): it does not fit
    d.fingers[0].locks.append(d.fingers[0].locks[0].model_copy(update={"after": 9}))
    r = validate(d, load_registry())
    assert any("finger 0 segment 9: brick_geometry" in e for e in r.errors), r.errors


def test_pin_wall_reduced_is_a_warning():
    d = Design.model_validate(FIX)
    d.fingers[0].segments[0].params.update({"height_mm": 8, "width_mm": 12, "pitch_mm": 10})
    r = validate(d, load_registry())
    assert not any("pin wall" in e for e in r.errors)
    assert any("brick_geometry" in w and "pin wall reduced" in w for w in r.warnings)


def test_two_actuators_on_one_finger_rejected():
    d = Design.model_validate(FIX); f = d.fingers[0]
    f.tendons.append(copy.deepcopy(f.tendons[0]))
    r = validate(d, load_registry())
    assert not r.ok and any("finger 0" in e and "tendon" in e for e in r.errors)


def test_passive_finger_on_iso50_rejected():
    d = Design.model_validate(FIX); d.fingers[0].tendons = []; d.fingers[0].antagonist = None
    r = validate(d, load_registry())
    assert not r.ok and any("passive" in e for e in r.errors)


def test_wall_below_material_minimum_rejected():
    d = Design.model_validate(FIX); d.fingers[0].segments[0].params["wall_mm"] = 0.3
    r = validate(d, load_registry()); assert not r.ok and any("wall_mm" in e for e in r.errors)


def test_finger_without_tendon_ok_only_for_dxl_joint():
    d = Design.model_validate(FIX); reg = load_registry(); reg["dxl_joint"].status = "available"
    f = d.fingers[0]; f.tendons = []; f.antagonist = None
    for s in f.segments: s.type = "dxl_joint"; s.params = {"servo": "xl330_m288", "pitch_mm": 35}  # dxl_joint min 34 (2026-10-14)
    f.locks = []
    r = validate(d, reg); assert not any("finger 0" in e and "tendon" in e for e in r.errors)
    assert r.mass_total_g >= r.mass_estimate_g + 11 * 18


def test_servo_proximal_tendon_distal_combination():
    d = Design.model_validate(FIX); reg = load_registry(); reg["dxl_joint"].status = "available"
    f = d.fingers[0]; f.locks = []
    f.segments[0] = Brick(type="dxl_joint", params={"pitch_mm": 35})  # dxl_joint min 34 (2026-10-14)
    # since 2026-10-27 the root and its palm pocket take the XL330 housing's 38.9 mm (was 20):
    # three such roots need the palm turned 30 deg, spacing 37 and an 86 mm disc
    # (docs/decisions/2026-10-27-root-height-built-section.md)
    assert any("palm" in e for e in validate(d, reg).errors)
    d.hub.params.update({"spacing_mm": 37, "diameter_mm": 86, "angle_deg": 30})
    assert validate(d, reg).ok, validate(d, reg).errors
    f.tendons[0].anchor_segment = 0
    assert any("distal of the last dxl_joint" in e for e in validate(d, reg).errors)


def test_servo_after_tendon_segment_has_no_cable_route():
    d = Design.model_validate(FIX); reg = load_registry(); reg["dxl_joint"].status = "available"
    f = d.fingers[0]; f.locks = []
    f.segments[3] = Brick(type="dxl_joint", params={"pitch_mm": 20})
    r = validate(d, reg)
    assert any("cable_in" in e and "vertebra" in e and "dxl_joint" in e for e in r.errors)


def test_pending_and_template_bricks_rejected():
    d = Design.model_validate(FIX); d.fingers[0].tip = Brick(type="pad_bristle")
    r = validate(d, load_registry()); assert any("pad_bristle has status template" in e for e in r.errors)


def test_unreachable_pose_rejected():
    d = Design.model_validate(FIX)
    assert validate(d, load_registry(), reach=True).ok       # about 160 mm TCP offset
    for f in d.fingers: f.segments = f.segments * 2            # about 177 mm fingers, 250 mm offset
    r = validate(d, load_registry(), reach=True)
    assert not r.ok and any("reach" in e for e in r.errors)


def test_mass_budget():
    d = Design.model_validate(FIX)
    for f in d.fingers:
        for s in f.segments: s.params.update({"height_mm": 30, "width_mm": 25, "pitch_mm": 16, "infill_pct": 100})
        f.segments = f.segments * 2
    r = validate(d, load_registry()); assert not r.ok and any("mass" in e for e in r.errors)


def test_frozen_library_enforced():
    d = Design.model_validate(FIX); reg = load_registry()
    r = validate(d, reg, library={"iso50", "palm", "finger_root", "taper", "intervertebral", "pad_plain", "route", "return_strip", "spool"})
    assert not r.ok and any("vertebra" in e and "frozen library" in e for e in r.errors)


def test_opening_below_minimum_rejected():
    d = Design.model_validate(FIX); d.hub.params["spacing_mm"] = 20
    for f in d.fingers: f.segments = f.segments[:5]; f.locks = f.locks[:3]; f.tendons[0].anchor_segment = 4   # 56.4 mm fingers
    r = validate(d, load_registry())
    assert any("opening" in e for e in r.errors)


def test_derived_designs_validate_without_crashing():
    reg = load_registry(); rng = np.random.default_rng(7); oks = 0
    # 300 draws: at the ~4 % blind validity rate (2026-10-19, 19 of 400) 100 draws miss all
    # valid designs about 2 % of the time, which seed 7 hit once the new bricks became drawable
    for k in range(300):
        d = derive(rng, reg, ["iso50", "rq85_finger"][k % 2], Provenance(agent="blind"))
        oks += validate(d, reg).ok
    assert oks > 0


def test_cli_validate(tmp_path):
    from typer.testing import CliRunner

    from biogripper.cli import app
    p = tmp_path / "d.json"; p.write_text(json.dumps(FIX))
    res = CliRunner().invoke(app, ["validate", str(p)])
    assert res.exit_code == 0, res.output
    assert json.loads(res.stdout)["ok"]
    bad = copy.deepcopy(FIX); bad["fingers"][0]["tendons"] = []; p.write_text(json.dumps(bad))
    assert CliRunner().invoke(app, ["validate", str(p)]).exit_code == 1


def test_finger_count_rule():
    reg = load_registry()
    d = copy.deepcopy(FIX)
    d["fingers"] = d["fingers"][:1]
    d["hub"]["params"]["finger_count"] = 1
    r = validate(Design.model_validate(d), reg)
    assert any(e.startswith("finger_count: complete gripper with 1 fingers") for e in r.errors), r.errors
    d = copy.deepcopy(FIX)
    d["hub"]["params"]["finger_count"] = 2      # palm says 2, three fingers listed
    errs = validate(Design.model_validate(d), reg).errors
    assert any(e.startswith("finger_count: palm finger_count differs") for e in errs), errs
    host = derive(np.random.default_rng(3), reg, "rq85_finger", Provenance(agent="blind"))
    assert len(host.fingers) == 2
    one = host.model_copy(update={"fingers": host.fingers[:1]})
    errs = validate(one, reg).errors
    assert any(e.startswith("finger_count: finger mount rq85_finger carries 1") for e in errs), errs


# ---- printable-bed length (follow-up of docs/decisions/2026-10-14-slice-oversize-parts.md)

def _bed_errors(r):
    return [e for e in r.errors if "nozzle area" in e or "bed diagonal" in e]


def test_bed_length_passes_the_fixture():
    from biogripper.grammar.validate import bed_diagonal_mm, finger_extent_mm

    reg = load_registry()
    d = Design.model_validate(FIX)
    r = validate(d, reg)
    assert r.ok and not _bed_errors(r), r.errors
    assert all(finger_extent_mm(f, reg)[1] < bed_diagonal_mm("tpu95a") for f in d.fingers)


def test_bed_length_rejects_the_blind_metre_long_return_strip():
    # design 2ea185969dba: eleven fin rays, a 997.6 mm strip the slicer refused (code -50)
    reg = load_registry()
    d = Design.model_validate_json(pathlib.Path("tests/fixtures/blind_long_return_strip.json").read_text())
    errs = _bed_errors(validate(d, reg))
    # since 2026-10-20 the check reads the compiled strip length (hole span + 2 x 3 mm ends,
    # `links.antagonist_context`): 1008 mm, not the 998 mm chain
    assert any(e.startswith("finger 0: return strip 1008 x 6 mm does not fit the 325 x 320 mm") for e in errs), errs
    assert not any(e.startswith(("finger 1", "finger 2")) for e in errs), errs


def test_bed_length_rejects_a_long_passive_finger_by_its_compiled_length():
    # no return strip; pitches sum to 60 mm (inside the 60 to 180 mm window) but the fin rays
    # lay out at length_mm each: 20 + 5 x 90 + 18 = 488 mm > 456 mm (325 x 320 mm diagonal)
    reg = load_registry()
    fin = {"type": "fin_ray", "params": {"pitch_mm": 12.0, "length_mm": 90.0}}
    finger = {"root": {"type": "finger_root"}, "taper": {"type": "taper", "params": {"kind": "sequence"}},
              "segments": [fin] * 5, "tip": {"type": "pad_plain"}}
    d = Design.model_validate({"mount": {"type": "rq85_finger"}, "fingers": [finger] * 2,
                               "provenance": {"agent": "human"}})
    errs = _bed_errors(validate(d, reg))
    assert errs == [f"finger {i}: compiled length 488 mm (root, chain 450 mm, tip) above the 456 mm bed diagonal"
                    for i in (0, 1)], errs
    finger["segments"] = [fin] * 4                         # 20 + 360 + 18 = 398 mm fits
    d = Design.model_validate({"mount": {"type": "rq85_finger"}, "fingers": [finger] * 2,
                               "provenance": {"agent": "human"}})
    assert not _bed_errors(validate(d, reg))


def test_derived_fingers_stay_within_the_bed():
    from biogripper.grammar.rules import MIN_SEGMENTS
    from biogripper.grammar.validate import bed_length_errors

    reg = load_registry()
    rng = np.random.default_rng(1001)
    for k in range(200):
        d = derive(rng, reg, ["iso50", "rq85_finger"][k % 2], Provenance(agent="blind"))
        for i, f in enumerate(d.fingers):
            assert len(f.segments) == MIN_SEGMENTS or not bed_length_errors(i, f, reg), (k, i)
            assert all(t.anchor_segment < len(f.segments) for t in f.tendons)
            assert all(lk.after < len(f.segments) - 1 for lk in f.locks)


def test_passive_wrist_stub_fails_only_on_status():
    d = Design.model_validate(FIX); d.wrist = Brick(type="wrist_cross_flexure")
    r = validate(d, load_registry())
    assert r.errors == ["wrist: wrist_cross_flexure has status template"], r.errors
    d.wrist = Brick(type="wrist_waterbomb", params={"panels": 3})   # max 6 -> 4 (2026-10-14)
    # retired 2026-11-14 (docs/decisions/2026-11-14-retire-waterbomb-miura.md): the same single error, now unavailable
    assert validate(d, load_registry()).errors == ["wrist: wrist_waterbomb has status unavailable"]


def test_wrist_slot_rejects_a_brick_of_another_family():
    d = Design.model_validate(FIX); d.wrist = Brick(type="vertebra")
    r = validate(d, load_registry()); assert "wrist: vertebra is not a wrist brick" in r.errors


# ---- the palm checked with the design's real roots, finger count and spools (2026-10-20)

def _hub_errors(r):
    return [e for e in r.errors if e.startswith("hub: brick_geometry")]


def test_palm_is_checked_with_the_real_roots_and_spools():
    from biogripper.grammar.effective import brick_contexts

    d = Design.model_validate(FIX); reg = load_registry()
    p = brick_contexts(d, reg)[id(d.hub)]
    assert (p["finger_count"], p["spool_count"]) == (3, 3)
    assert p["root_depth_mm"] == 24.5 and p["root_width_mm"] == 18.0
    r = validate(d, reg)
    assert r.ok and any("one XL330 bay for 3 spool tendons" in w for w in r.warnings), r.warnings


def test_three_spools_on_one_bay_fail_when_the_bay_rule_is_an_error(monkeypatch):
    from biogripper.grammar import validate as V

    monkeypatch.setattr(V, "SPOOL_BAY_IS_ERROR", True)
    r = validate(Design.model_validate(FIX), load_registry())
    assert _hub_errors(r) == [("hub: brick_geometry: palm: one XL330 bay for 3 spool tendons; "
                              "couple the tendons (P5 nylon coupler) or move the servos to a "
                              "servo hub (Task 26)")], r.errors


def test_roots_too_wide_for_the_spacing_fail():
    d = Design.model_validate(FIX)
    d.hub.params["spacing_mm"] = 22
    for f in d.fingers:
        f.root.params["base_w_mm"] = 25
    r = validate(d, load_registry())
    assert any("neighbouring root pockets overlap" in e for e in _hub_errors(r)), r.errors


def test_recorded_fixture_and_first_finger_palms_hold_their_roots():
    # 24.5 x 18 mm roots at 40 mm spacing: the farthest footprint corner is at r = 36.5 mm on
    # the 74 mm disc; the triangle bound used until 2026-10-21 said 38.3 mm and rejected them
    # (docs/decisions/2026-10-21-palm-deep-roots.md); a 72 mm disc does not hold them
    reg = load_registry()
    for path in ("tests/fixtures/vertebral_3finger.json",
                 "tests/fixtures/first_finger_cfd08e0de7ef.json"):
        d = Design.model_validate_json(pathlib.Path(path).read_text())
        assert validate(d, reg).ok, (path, validate(d, reg).errors)
        d.hub.params["diameter_mm"] = 72
        assert validate(d, reg).errors == [("hub: brick_geometry: palm: root pockets reach "
                                            "r = 36.5 mm, past the 72 mm disc")], path
