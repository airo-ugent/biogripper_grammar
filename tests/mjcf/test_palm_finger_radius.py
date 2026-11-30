"""Palm finger placement in the MJCF follows the CAD palm (2026-11-04,
docs/decisions/2026-11-04-stale-archive-reruns.md section 2): each root's centre sits at
`hub.finger_radius(n, spacing_mm)` from the palm axis, spacing / 2 for two fingers and the chord's
circumradius spacing / (2 sin(pi / n)) for three. Before 2026-11-04 every finger sat at spacing / 2."""

import json
import math
import pathlib

import mujoco
import pytest

from biogripper.compiler.cad.hub import PalmCAD, finger_radius
from biogripper.compiler.mjcf.build_mjcf import build_mjcf, palm_finger_radius_m
from biogripper.compiler.mjcf.calibration import CalibParams
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.effective import hub_context, with_context
from biogripper.grammar.schema import Design

FIX = pathlib.Path("tests/fixtures")


@pytest.fixture(scope="module")
def reg():
    return load_registry()


@pytest.fixture(scope="module")
def cal():
    return CalibParams.load()


def load(name: str) -> Design:
    p = FIX / f"{name}.json" if (FIX / f"{name}.json").exists() else pathlib.Path(f"tests/cad/data/{name}.json")
    return Design.model_validate_json(p.read_text())


def root_radii(xml: str, n: int) -> list[float]:
    m = mujoco.MjModel.from_xml_string(xml)
    out = []
    for i in range(n):
        b = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, f"f{i}_root")
        out.append(math.hypot(*m.body_pos[b][:2]))
    return out


@pytest.mark.parametrize("n,s", [(1, 40.0), (2, 40.0), (2, 31.7), (3, 40.0), (3, 26.12), (3, 49.82), (4, 40.0)])
def test_radius_is_the_cad_radius(n, s):
    want = 0.0 if n == 1 else finger_radius(n, s) / 1000
    assert palm_finger_radius_m(n, {"spacing_mm": s}) == pytest.approx(want, abs=1e-15)


def test_three_fingers_circumradius():
    assert palm_finger_radius_m(3, {"spacing_mm": 40}) == pytest.approx(0.040 / math.sqrt(3), rel=1e-12)
    assert palm_finger_radius_m(3, {"spacing_mm": 40}) / 0.040 == pytest.approx(0.57735, abs=1e-5)


def test_two_fingers_keep_the_old_expression():
    # bit for bit the pre-2026-11-04 `spacing / 2000`, so two-finger MJCF stays byte-identical
    for s in (26.12, 31.7, 40.0, 49.82, 33.333):
        assert palm_finger_radius_m(2, {"spacing_mm": s}) == s / 2000


@pytest.mark.parametrize("name", ["vertebral_3finger", "blind_long_return_strip", "first_finger_cfd08e0de7ef",
                                  "coupler_strip_3finger_16a9aed2c916"])
def test_three_finger_roots_on_the_cad_pocket_radius(name, reg, cal):
    d = load(name)
    assert len(d.fingers) == 3
    hp = with_context(d.hub, reg, hub_context(d, reg))
    rc = PalmCAD().dims(hp)["rc"] / 1000
    for r in root_radii(build_mjcf(d, reg, cal), 3):
        assert r == pytest.approx(rc, abs=1e-9)
    s = float(hp["spacing_mm"]) / 1000
    assert rc == pytest.approx(s / math.sqrt(3), rel=1e-9)   # 0.577 x spacing, not spacing / 2


@pytest.mark.parametrize("name", ["core_finger", "microspine_finger", "rolling_contact_finger", "tread_finger",
                                  "buckle_ring_wrist"])
def test_two_finger_roots_at_half_spacing(name, reg, cal):
    d = load(name)
    assert len(d.fingers) == 2
    hp = with_context(d.hub, reg, hub_context(d, reg))
    for r in root_radii(build_mjcf(d, reg, cal), 2):
        assert r == pytest.approx(float(hp["spacing_mm"]) / 2000, abs=1e-9)
        assert r == pytest.approx(PalmCAD().dims(hp)["rc"] / 1000, abs=1e-9)


def test_single_finger_on_axis(reg, cal):
    raw = json.loads((FIX / "core_finger.json").read_text())
    raw.pop("design_id", None)
    raw["fingers"] = raw["fingers"][:1]
    raw["hub"]["params"]["finger_count"] = 1
    d = Design.model_validate(raw)
    assert root_radii(build_mjcf(d, reg, cal), 1) == [pytest.approx(0.0, abs=1e-12)]
