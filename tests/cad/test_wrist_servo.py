"""`wrist` servo parameter (docs/decisions/2026-10-21-wrist-servo.md): the drive's drum, mount
pocket and bay from the servo envelope (`kit.servo`), the available moment under the D5 load,
and the stack's parts independent of the servo."""

import hashlib
import pathlib

import pytest

from biogripper.compiler.cad.actuator import SpoolCAD
from biogripper.compiler.cad.assemble import compile_design
from biogripper.compiler.cad.base import export_part
from biogripper.compiler.cad.kit import FIT_CLEARANCE_MM, WALL_MM, servo
from biogripper.compiler.cad.wrist import WRIST_SERVOS, WristCAD, drum_radius_mm
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.effective import part_count
from biogripper.grammar.schema import Brick, Design

REG = load_registry()
C = FIT_CLEARANCE_MM
# moment needed to hold the tendon wrist straight under the D5 load on the wrist bench
# (bench.yaml groups.wrists: 300 g payload, 5 N at the TCP 100 mm past the hub seat), over the
# corners of segments x pitch: 2 x 4 mm and 3 x 16 mm (decision table)
NEED_MIN_NM, NEED_MAX_NM = 0.860, 1.189


def _p(**kw) -> dict:
    p = with_defaults(Brick(type="wrist", params=kw), REG["wrist"])
    p.setdefault("hub_diameter_mm", 74.0)
    return p


def test_yaml_offers_the_dxl_joint_servos_with_xl330_default():
    ps = REG["wrist"].params["servo"]
    assert list(ps.enum) == list(REG["dxl_joint"].params["servo"].enum) == list(WRIST_SERVOS)
    assert ps.default == "xl330_m288"
    assert REG["wrist"].mass_servo_g == REG["dxl_joint"].mass_servo_g


@pytest.mark.parametrize("model,r", [("xl330_m288", 7.0), ("xc330_m288", 7.0), ("xm430_w350", 11.5)])
def test_drum_is_the_smallest_spool_the_horn_screws_allow(model, r):
    assert drum_radius_mm(model) == pytest.approx(r)
    q = WristCAD().drum_params(_p(servo=model))
    assert q == {"servo": model, "spool_radius_mm": r, "pulley": "round"}
    assert SpoolCAD().check(q) == []
    assert SpoolCAD().dims(q)["counterbore"]


@pytest.mark.parametrize("model", WRIST_SERVOS)
def test_bay_and_pocket_follow_the_servo_envelope(model):
    W, H, D = servo(model)["body_mm"]
    g = WristCAD().drive(_p(servo=model))
    assert g["pocket_mm"] == pytest.approx([W + 2 * C, D + 2 * C, H + C])
    assert g["bay_mm"] == pytest.approx([W + 2 * C + 2 * WALL_MM, D + 2 * C + 2 * WALL_MM, H + C + WALL_MM])
    bay = WristCAD().bay(_p(servo=model))
    assert bay.is_valid and len(bay.solids()) == 1
    bb = bay.bounding_box()
    assert [bb.size.X, bb.size.Y, bb.size.Z] == pytest.approx(g["bay_mm"], abs=0.3)
    drum = WristCAD().drum(_p(servo=model))
    assert drum.is_valid
    assert drum.bounding_box().size.X == pytest.approx(2 * (g["drum_radius_mm"] + 2.0), abs=0.3)


def test_available_moment_per_servo_under_the_d5_load():
    """XL330 sags on the tendon wrist, XC330 and XM430 hold it."""
    m = {s: WristCAD().drive(_p(servo=s, family="vertebra"))["moment_nm"] for s in WRIST_SERVOS}
    assert m["xl330_m288"] == pytest.approx(0.52 * 9.05 / 7.0, rel=1e-3)
    assert m["xl330_m288"] < NEED_MIN_NM
    assert m["xc330_m288"] > NEED_MAX_NM
    assert m["xm430_w350"] > NEED_MAX_NM


def _sha(part, name: str, tmp: pathlib.Path) -> str:
    stl, _ = export_part(part, name, tmp)
    return hashlib.sha256(pathlib.Path(stl).read_bytes()).hexdigest()


def test_stack_parts_do_not_depend_on_the_servo(tmp_path):
    for kw in ({"segments": 2, "pitch_mm": 10.0}, {"segments": 3, "pitch_mm": 16.0}):
        ref = {n: _sha(pt, n, tmp_path / "xl") for n, pt in WristCAD().parts(_p(**kw))}
        for s in WRIST_SERVOS:
            got = {n: _sha(pt, n, tmp_path / s) for n, pt in WristCAD().parts(_p(servo=s, **kw))}
            assert got == ref, s


def test_compile_emits_the_drum_and_the_servo(tmp_path):
    base = Design.model_validate_json(pathlib.Path("tests/fixtures/vertebral_3finger.json").read_text())
    for s, grams in (("xl330_m288", 18.0), ("xm430_w350", 82.0)):
        d = base.model_copy(deep=True)
        d.wrist = Brick(type="wrist", params={"segments": 2, "pitch_mm": 10.0, "servo": s})
        r = compile_design(d, REG, tmp_path / s)
        names = [p.name for p in r.parts]
        assert "wrist_drum" in names and {"wrist_ring", "wrist_seg00", "wrist_seg01", "wrist_plate"} <= set(names)
        assert len(names) == part_count(d, REG)
        row = [b for b in r.bom if b["part"] == "wrist_drive_servo"]
        assert row == [{"part": "wrist_drive_servo", "brick": "wrist", "qty": 1, "material": s, "mass_g": grams}]
        drum = next(p for p in r.parts if p.name == "wrist_drum")
        assert drum.brick == "spool"
