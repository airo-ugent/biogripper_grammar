"""Part budget with each tip's own part count (2026-10-21,
docs/decisions/2026-10-21-part-budget-per-tip.md): the chain budget keeps its figures, the drawn
design is held to the spec's 60-part cap with `effective.part_count` (pad_miura 1 + 2 rows), and
only designs over the cap change."""

import copy
import pathlib

import numpy as np
import pytest

from biogripper.compiler.cad.tips import MIURA_ROWS_MIN, miura_rows
from biogripper.grammar import rules
from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.effective import finger_part_count, part_count, parts_of
from biogripper.grammar.schema import Brick, Design, Provenance
from biogripper.grammar.validate import MAX_PARTS

REG = load_registry()
MIURA = {k: (v.model_copy(update={"status": "available"}) if k == "pad_miura" else v)
         for k, v in REG.items()}


def test_budget_figures_are_those_of_before():
    """With today's wrists (largest `wrist` at three segments, 5 parts) and the tip reservation
    of 2, the chain budgets are the pre-2026-10-21 figures, so the chain draws do not move."""
    assert rules._wrist_reserve(REG) == 5 == rules._wrist_reserve(None)
    for k, hub, want in ((2, True, 20), (3, True, 11), (2, False, 23), (3, False, 13)):
        assert rules._part_budget(k, hub, REG) == want == rules._part_budget(k, hub)
    # a known tip: max(TIP_RESERVE, its parts)
    assert rules._part_budget(3, True, REG, tip_parts=9) == 17 - 4 - 9
    assert rules._part_budget(3, True, REG, tip_parts=1) == 11


def test_tip_part_counts_come_from_the_template():
    p = with_defaults(Brick(type="pad_miura"), REG["pad_miura"])
    assert parts_of("pad_miura", p) == 1 + 2 * miura_rows(p)["rows"] == 9
    assert parts_of("tip_nail_scoop", {}) == 2
    assert parts_of("tip_bistable", {"frame": "pla"}) == 2 and parts_of("tip_bistable", {"frame": "none"}) == 1
    assert parts_of("pad_plain", {}) == 1


@pytest.mark.parametrize("fx", sorted(pathlib.Path("tests/fixtures").glob("*.json")))
def test_finger_counts_sum_to_the_design_count(fx):
    d = Design.model_validate_json(fx.read_text())
    top = 1 + (1 if d.hub is not None else 0) + (parts_of(d.wrist.type, with_defaults(d.wrist, REG[d.wrist.type]))
                                                  if d.wrist is not None else 0)
    extra = part_count(d, REG) - top - sum(finger_part_count(f, REG) for f in d.fingers)
    assert extra in (0, 2)        # 2: a coupler's yoke and spool


def _over_cap() -> Design:
    """A derived three-finger palm whose tips, made 4-row Miura pads, break the cap."""
    for seed in range(400):
        rng = np.random.default_rng(seed)
        d = rules.derive(rng, MIURA, "iso50", Provenance(agent="blind"), finger_count=3)
        for f in d.fingers:
            f.tip = Brick(type="pad_miura", params={"length_mm": 50.0})
        if part_count(d, MIURA) > MAX_PARTS + 4:
            return d
    raise AssertionError("no design over the cap in 400 seeds")


def test_fit_takes_miura_rows_before_segments():
    d = _over_cap()
    segs = [len(f.segments) for f in d.fingers]
    rows0 = [miura_rows(with_defaults(f.tip, MIURA["pad_miura"]))["rows"] for f in d.fingers]
    over = part_count(d, MIURA) - MAX_PARTS
    out = rules._fit_parts(copy.deepcopy(d), MIURA)
    assert part_count(out, MIURA) <= MAX_PARTS
    rows = [miura_rows(with_defaults(f.tip, MIURA["pad_miura"]))["rows"] for f in out.fingers]
    assert all(MIURA_ROWS_MIN <= r <= r0 for r, r0 in zip(rows, rows0, strict=True))
    spare = sum(rows0) - MIURA_ROWS_MIN * len(rows0)
    # whole rows, no more than needed, then segments only when the rows run out
    assert sum(rows0) - sum(rows) == min(-(-over // 2), spare)
    if 2 * spare >= over:
        assert [len(f.segments) for f in out.fingers] == segs
    else:
        assert sum(len(f.segments) for f in out.fingers) < sum(segs)


def test_fit_drops_segments_when_rows_are_spent():
    d = _over_cap()
    for f in d.fingers:   # two rows already: nothing left to take from the tips
        f.tip = Brick(type="pad_miura", params={"length_mm": 20.5, "panel_mm": 8.0, "acute_deg": 55})
        assert miura_rows(with_defaults(f.tip, MIURA["pad_miura"]))["rows"] == MIURA_ROWS_MIN
    while part_count(d, MIURA) <= MAX_PARTS:
        f = max(d.fingers, key=lambda f: len(f.segments))
        f.segments.append(copy.deepcopy(f.segments[-1]))
    n0 = sum(len(f.segments) for f in d.fingers)
    out = rules._fit_parts(copy.deepcopy(d), MIURA)
    assert part_count(out, MIURA) <= MAX_PARTS
    assert sum(len(f.segments) for f in out.fingers) < n0
    for f in out.fingers:
        assert all(lk.after < len(f.segments) - 1 for lk in f.locks)
        assert all(t.anchor_segment < len(f.segments) for t in f.tendons)


def test_only_designs_over_the_cap_change(monkeypatch):
    """The fit consumes no draw: with pad_miura usable, every derived design is the design the
    unfitted derive gives, except those over the cap, and the streams stay in step."""
    def run(fit: bool) -> list[Design]:
        if not fit:
            monkeypatch.setattr(rules, "_fit_parts", lambda d, reg: d)
        rng = np.random.default_rng(1001)
        # 180 draws: the first over-cap design is draw 161 since the wrist's servo draw
        # shifted the stream (2026-10-21, docs/decisions/2026-10-21-wrist-servo.md; 60 before)
        out = [rules.derive(rng, MIURA, "iso50", Provenance(agent="blind"), finger_count=3)
               for _ in range(180)]
        monkeypatch.undo()
        return out

    fitted, raw = run(True), run(False)
    assert sum(part_count(b, MIURA) > MAX_PARTS for b in raw) >= 1   # one in these 180 draws
    for a, b in zip(fitted, raw, strict=True):
        assert part_count(a, MIURA) <= MAX_PARTS
        if part_count(b, MIURA) <= MAX_PARTS:
            assert a.design_id == b.design_id


def test_today_registry_derives_nothing_over_the_cap():
    rng = np.random.default_rng(1001)
    for _ in range(60):
        d = rules.derive(rng, REG, "iso50", Provenance(agent="blind"), finger_count=3)
        assert part_count(d, REG) <= MAX_PARTS


def test_retip_holds_the_cap():
    d = _over_cap()
    d = rules._fit_parts(d, MIURA)
    rng = np.random.default_rng(7)
    for _ in range(30):
        m = copy.deepcopy(d)
        rules._apply("retip", m, rng, MIURA)
        assert part_count(m, MIURA) <= MAX_PARTS
