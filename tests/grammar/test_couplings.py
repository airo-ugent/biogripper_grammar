"""Parameter couplings in `rules.derive` (docs/decisions/2026-10-20-parameter-ranges.md).

Every coupled draw must pass the template's own `check()` (validator `brick_geometry`) with the
parameters the compiler builds it with, so the closed forms in `rules.py` cannot drift from the
templates unnoticed; and the length rule counts each segment's effective length.
"""

import numpy as np
import pytest

from biogripper.grammar.bricks import load_registry
from biogripper.grammar.effective import segment_context
from biogripper.grammar.rules import (
    ROUTE_CHANNEL_MM,
    _route,
    _segments,
    _spool,
    _wrist,
    derive,
    segment_families,
)
from biogripper.grammar.schema import Brick, Design, Finger, Provenance, Tendon
from biogripper.grammar.validate import (
    _geometry_is_warning,
    brick_geometry,
    finger_length_mm,
    validate,
)

REG = load_registry()


def _hard(b, ctx=None) -> list[str]:
    return [e for e in brick_geometry(b, REG[b.type], ctx) if not _geometry_is_warning(e)]


def _finger(segs, ch: float) -> Finger:
    route = Brick(type="route", params={"channel_mm": ch})
    return Finger(root=Brick(type="finger_root"), taper=Brick(type="taper", params={"kind": "sequence"}),
                  segments=segs, tip=Brick(type="pad_plain"),
                  tendons=[Tendon(actuator=Brick(type="spool"), anchor_segment=len(segs) - 1, route=route)])


@pytest.mark.parametrize("fam", segment_families(REG))
def test_coupled_chains_pass_their_template_check(fam):
    rng = np.random.default_rng(2026_10_20)
    for k in range(60):
        lo, hi = ROUTE_CHANNEL_MM["tpu_strip" if k % 3 == 0 else "nylon_0_7"]
        ch = round(float(rng.uniform(lo, hi)), 2)
        segs, _ = _segments(rng, REG, fam, ch=ch, locked=fam == "vertebra" and k % 2 == 0)
        f = _finger(segs, ch)
        if fam == "vertebra" and k % 2 == 0:   # locks on the first half, as `_locks` places them
            from biogripper.grammar.schema import Lock

            f.locks = [Lock(type="intervertebral", after=i, params={"boss_r_mm": 8.0})
                       for i in range(max(1, len(segs) // 2)) if i < len(segs) - 1]
        for j, (s, p) in enumerate(zip(f.segments, segment_context(f, REG), strict=True)):
            assert not _hard(s, p), (fam, k, j, ch, s.params, _hard(s, p))


def test_coupled_actuators_routes_and_wrists_pass_their_check():
    rng = np.random.default_rng(7)
    for _ in range(200):
        r = _route(rng, REG)
        lo, hi = ROUTE_CHANNEL_MM[r.params["tendon"]]
        assert lo <= r.params["channel_mm"] <= hi
        assert not _hard(_spool(rng, REG))
        for w in ("wrist", "wrist_buckle_ring"):
            b = _wrist(rng, REG, w)
            assert not _hard(b), (b.params, _hard(b))


def test_derived_palms_pass_their_check_and_the_opening():
    rng = np.random.default_rng(11)
    for k in range(80):
        d = derive(rng, REG, "iso50", Provenance(agent="blind"), finger_count=2 + k % 2)
        assert not _hard(d.hub), (d.hub.params, _hard(d.hub))
        assert not any("opening" in e for e in validate(d, REG).errors)


def test_blind_derivations_are_mostly_valid():
    # before 2026-10-20: 52 of 2000 blind derivations valid (2.6 %, seed 1001)
    rng = np.random.default_rng(1001)
    ok = sum(validate(derive(rng, REG, ["iso50", "rq85_finger"][k % 2], Provenance(agent="blind"),
                             finger_count=(2, 3)[k % 2] if k % 4 < 2 else None), REG).ok for k in range(120))
    assert ok >= 0.8 * 120, ok


def test_finger_length_counts_each_segments_effective_length():
    js = Brick(type="jamming_string", params={"bead_count": 8, "pitch_mm": 9.0})
    f = _finger([js], 1.5)
    assert finger_length_mm(f, REG) == pytest.approx(72.0)          # not 9 mm
    fr = Brick(type="fin_ray", params={"length_mm": 90.0, "pitch_mm": 12.0})
    assert finger_length_mm(_finger([fr], 1.5), REG) == pytest.approx(90.0)
    v = Brick(type="vertebra", params={"pitch_mm": 10.0})
    assert finger_length_mm(_finger([v] * 7, 1.5), REG) == pytest.approx(70.0)


def test_an_eight_bead_jamming_finger_is_not_too_short():
    js = Brick(type="jamming_string", params={"bead_count": 8, "pitch_mm": 9.0})
    f = _finger([js], 1.5)
    d = Design(mount=Brick(type="rq85_finger"), fingers=[f, f], provenance=Provenance(agent="human"))
    assert not any("length" in e for e in validate(d, REG).errors), validate(d, REG).errors


def test_coupled_nail_scoop_tips_pass_their_check():
    """`_couple_tip` (docs/decisions/2026-10-20-tip-template-fixes.md): a tip_nail_scoop drawn
    uniformly on any chain is rebuilt from the clauses its template leaves on the finger's last
    section; the brick is status `template`, so `_tip` does not draw it yet."""
    from biogripper.grammar.effective import brick_contexts
    from biogripper.grammar.rules import _couple_tip, sample_params

    rng = np.random.default_rng(2026_10_20)
    n_hinged = 0
    for k in range(120):
        fam = ["vertebra", "flexure", "fin_ray"][k % 3]
        segs, _ = _segments(rng, REG, fam, ch=1.5, locked=False)
        f = _finger(segs, 1.5)
        f.tip = Brick(type="tip_nail_scoop", params=sample_params(rng, REG["tip_nail_scoop"]))
        _couple_tip(rng, REG, f)
        d = Design(mount=Brick(type="iso50"), fingers=[f], provenance=Provenance(agent="human"))
        ctx = brick_contexts(d, REG, antagonists=False)[id(f.tip)]
        assert not _hard(f.tip, ctx), (fam, f.tip.params, _hard(f.tip, ctx))
        n_hinged += int(f.tip.params["yield_deg"]) > 0
    assert n_hinged >= 40, n_hinged          # the hinge is kept wherever the section allows it


def _coupled_tips(tip: str, seed: int, n: int, **over):
    from biogripper.grammar.effective import brick_contexts
    from biogripper.grammar.rules import _couple_tip, sample_params

    rng = np.random.default_rng(seed)
    for k in range(n):
        fam = ["vertebra", "flexure", "fin_ray"][k % 3]
        segs, _ = _segments(rng, REG, fam, ch=1.5, locked=False)
        f = _finger(segs, 1.5)
        f.tip = Brick(type=tip, params={**sample_params(rng, REG[tip]), **over})
        _couple_tip(rng, REG, f)
        d = Design(mount=Brick(type="iso50"), fingers=[f], provenance=Provenance(agent="human"))
        yield fam, f.tip, brick_contexts(d, REG, antagonists=False)[id(f.tip)]


def test_coupled_miura_tips_pass_their_check():
    """`_couple_miura` (docs/decisions/2026-10-21-pad_miura-template.md): a uniform draw of the
    eight ranges on any chain is repaired to 2 to 4 rows, a stack that leaves a pedestal and a
    zigzag that leaves every panel end and key; status `template`, so `_tip` does not draw it yet."""
    from biogripper.compiler.cad.tips import miura_rows

    rows, grown = [], 0
    for fam, tip, ctx in _coupled_tips("pad_miura", 2026_10_21, 120):
        assert not _hard(tip, ctx), (fam, tip.params, _hard(tip, ctx))
        assert not check_params_errors(tip), tip.params
        rows.append(miura_rows(ctx)["rows"])
        msgs = brick_geometry(tip, REG["pad_miura"], ctx)
        assert all("pad grown to" in m for m in msgs), msgs    # never the rows cap
        grown += bool(msgs)
    assert set(rows) <= {2, 3, 4} and len(set(rows)) >= 2
    assert grown < 120, grown                 # sections that hold the face keep their width


def check_params_errors(b) -> list[str]:
    from biogripper.grammar.bricks import check_params

    return check_params(b, REG[b.type])


def test_coupled_framed_bistable_tips_pass_their_check():
    """`_couple_bistable` (2026-10-21): a framed leaf keeps a 1.5 mm slot on any section, by
    snap_n where one fits, else frame none."""
    framed = 0
    for fam, tip, ctx in _coupled_tips("tip_bistable", 2026_10_21, 90, frame="pla"):
        assert not _hard(tip, ctx), (fam, tip.params, _hard(tip, ctx))
        assert tip.params["material"] in ("tpu95a", "petg")
        framed += tip.params["frame"] == "pla"
    assert framed >= 30, framed


def test_derived_palms_stay_in_the_spec_grammar():
    """`derive` draws palms from finger_count 2 or 3 without `layout` (k in {2, 3}, spec 4.3),
    the same random stream as before the bird layouts (docs/decisions/2026-10-21-palm-layout.md)."""
    from biogripper.grammar.rules import _spec_palm, sample_params

    spec = _spec_palm(REG["palm"])
    assert "layout" not in spec.params and spec.params["finger_count"].enum == [2, 3]
    assert list(spec.params) == ["finger_count", "spacing_mm", "angle_deg", "diameter_mm", "material"]
    a = sample_params(np.random.default_rng(5), spec)
    b = sample_params(np.random.default_rng(5), REG["palm"].model_copy(update={"params": {
        k: v for k, v in REG["palm"].params.items() if k != "layout"} | {
        "finger_count": REG["palm"].params["finger_count"].model_copy(update={"enum": [2, 3]})}}))
    assert a == b
    rng = np.random.default_rng(3)
    for _ in range(60):
        d = derive(rng, REG, "iso50", Provenance(agent="blind"))
        assert "layout" not in d.hub.params and d.hub.params["finger_count"] in (2, 3)
