"""Palm tendon holes under each root's own channel (docs/decisions/2026-11-04-palm-root-hole-
alignment.md): the hole follows the root the inserts centre in its pocket, the compiler fails a
palm whose root channel misses its hole by more than the tendon's clearance in it."""

import math
import pathlib

import pytest

import biogripper.compiler.cad.assemble as A
from biogripper.compiler.cad.assemble import compile_design, palm_root_alignment
from biogripper.compiler.cad.hub import TENDON_HOLE_MM, PalmCAD
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.effective import STRIP_PLAY_MM, hub_context, with_context
from biogripper.grammar.sampler import sample_blind
from biogripper.grammar.schema import Design

REG = load_registry()
PER_ROOT = ("root_depths_mm", "root_channel_depths_mm")
COUPLER = pathlib.Path("tests/cad/data/coupler_strip_3finger_16a9aed2c916.json")


def _load(path: str | pathlib.Path) -> Design:
    return Design.model_validate_json(pathlib.Path(path).read_text())


def _old(d: Design) -> dict:
    """The hub parameters without the per-root keys: every hole for the deepest root."""
    hp = with_context(d.hub, REG, hub_context(d, REG))
    return {k: v for k, v in hp.items() if k not in PER_ROOT}


def test_render_design_roots_were_off_and_are_on_their_holes():
    d = _load(COUPLER)
    before = palm_root_alignment(d, REG, _old(d))
    assert [round(r["miss_mm"], 2) for r in before] == [4.73, 0.25, 1.93]   # coupler-strip entry
    assert all(r["miss_mm"] > r["tol_mm"] for r in before)
    after = palm_root_alignment(d, REG)
    assert all(r["miss_mm"] < 1e-9 for r in after)
    # strip tolerance: the hole's play round the strip's diagonal
    for r in after:
        assert STRIP_PLAY_MM <= r["tol_mm"] <= STRIP_PLAY_MM + 0.01 + 1e-9


def test_hole_is_under_the_channel_the_root_template_reports():
    """Root depth h, channel c: the hole lies h / 2 - (1.2 + c / 2) inward of the pocket centre."""
    d = _load("tests/fixtures/rolling_contact_finger.json")
    hp = with_context(d.hub, REG, hub_context(d, REG))
    assert hp["root_depths_mm"] == [16.0, 18.0]
    g = PalmCAD().dims(hp)
    for (xy, hd), h, a in zip(PalmCAD().tendon_holes(hp), (16.0, 18.0), PalmCAD().angles(hp), strict=True):
        assert hd == TENDON_HOLE_MM
        r = g["rc"] - (h / 2 - (1.2 + 1.5 / 2))
        assert math.hypot(*xy) == pytest.approx(r, abs=1e-9)
        assert math.degrees(math.atan2(xy[1], xy[0])) % 360 == pytest.approx(a % 360, abs=1e-9)


@pytest.mark.parametrize("fixture", ["vertebral_3finger", "first_finger_cfd08e0de7ef", "core_finger",
                                     "tread_finger", "microspine_finger", "buckle_ring_wrist"])
def test_equal_roots_keep_their_context(fixture):
    """Palms with equal roots get no per-root keys, so their palm is the one they had."""
    d = _load(f"tests/fixtures/{fixture}.json")
    ctx = hub_context(d, REG)
    assert not any(k in ctx for k in PER_ROOT)
    assert all(r["miss_mm"] < 1e-9 for r in palm_root_alignment(d, REG))


def test_cord_tolerance_is_the_cord_clearance_in_the_hole():
    d = _load("tests/fixtures/rolling_contact_finger.json")
    for r in palm_root_alignment(d, REG):
        assert r["tol_mm"] == pytest.approx((TENDON_HOLE_MM - 0.7) / 2)


def test_compile_fails_a_palm_off_its_roots(tmp_path, monkeypatch):
    d = _load("tests/fixtures/rolling_contact_finger.json")
    res = compile_design(d, REG, root=tmp_path / "now")
    assert not [e for e in res.geometry if "palm tendon hole" in e]
    # the palm as it was before the entry (holes for the deepest root): the render design fails
    real = A.hub_context

    def old_ctx(d_, reg_):
        return {k: v for k, v in real(d_, reg_).items() if k not in PER_ROOT}

    monkeypatch.setattr(A, "hub_context", old_ctx)
    dc = _load(COUPLER)
    res = compile_design(dc, REG, root=tmp_path / "old")
    msgs = [e for e in res.geometry if "palm tendon hole" in e]
    assert len(msgs) == 3 and msgs[0].startswith("hub: f0 root channel 4.73 mm off")


def test_blind_palms_have_no_miss():
    ds = [d for d in sample_blind(150, 1001, REG) if d.hub is not None]
    assert len(ds) > 50
    old = 0
    for d in ds:
        assert all(r["miss_mm"] <= r["tol_mm"] for r in palm_root_alignment(d, REG)), d.design_id
        old += any(r["miss_mm"] > r["tol_mm"] for r in palm_root_alignment(d, REG, _old(d)))
    assert old > len(ds) / 2     # 1,196 of 1,371 at 2,000 draws
