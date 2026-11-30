import json
import pathlib

import pytest

from biogripper.grammar.bricks import load_registry, with_defaults
from biogripper.grammar.schema import Brick, Design
from biogripper.grammar.validate import finger_length_mm, segment_section_mm
from biogripper.search.descriptors import (
    BINS,
    b1_class,
    b2_slenderness,
    b3_compliance,
    b3_predicted,
    cell_index,
    load_config,
)

FIX = json.loads(pathlib.Path("tests/fixtures/vertebral_3finger.json").read_text())


def test_b1_three_finger_without_and_with_wrist():
    d = Design.model_validate(FIX); assert b1_class(d) == 2
    d.wrist = Brick(type="wrist", params={"segments": 2, "family": "vertebra"}); assert b1_class(d) == 5


def test_b3_wrist_kind_from_the_registry():
    reg = load_registry(); d = Design.model_validate(FIX)
    d.wrist = Brick(type="dxl_wrist"); servo = b3_predicted(d, reg)
    d.wrist = Brick(type="wrist_cross_flexure"); passive = b3_predicted(d, reg)
    assert 0 < passive < servo


def test_b1_finger_set_and_two_finger():
    d = Design.model_validate(FIX); d.fingers = d.fingers[:2]; d.hub.params["finger_count"] = 2
    assert b1_class(d) == 1
    d.mount = Brick(type="rq85_finger"); d.hub = None
    assert b1_class(d) == 0


def test_b2_grows_with_longer_thinner_fingers():
    reg = load_registry(); d = Design.model_validate(FIX); base = b2_slenderness(d, reg)
    assert 7 < base < 7.5          # 89.9 mm over 12.5 mm (fixture taper of 2026-10-14)
    for f in d.fingers:
        for s in f.segments: s.params["width_mm"] = 8
    assert b2_slenderness(d, reg) > base


def test_b2_uses_the_validators_chain_length_on_the_jamming_fixture():
    # 2026-10-20: b2 summed pitch_mm (an eight-bead segment measured 9 mm); it now sums
    # validate.chain_lengths_mm, the validator's finger length (72 mm)
    reg = load_registry(); d = Design.model_validate(FIX)
    js = Brick(type="jamming_string", params={"bead_count": 8, "pitch_mm": 9.0})
    for f in d.fingers:
        f.segments = [js.model_copy(deep=True)]
        f.locks = []
        for t in f.tendons:
            t.anchor_segment = 0
    f = d.fingers[0]
    assert finger_length_mm(f, reg) == pytest.approx(72.0)
    width = segment_section_mm("jamming_string", with_defaults(f.segments[0], reg["jamming_string"]))[0]
    assert b2_slenderness(d, reg) == pytest.approx(72.0 / width)
    assert b2_slenderness(d, reg) > 9.0 / width * 7          # the pitch sum gave 9 / width


def test_b2_unchanged_for_pitch_only_chains():
    # vertebra chains: the chain length is the pitch sum, the fixture keeps 89.9 mm / 12.5 mm
    reg = load_registry(); d = Design.model_validate(FIX)
    assert 7.19 < b2_slenderness(d, reg) < 7.2


def test_b3_measured_and_placeholder():
    reg = load_registry(); d = Design.model_validate(FIX)
    assert b3_compliance({"lateral_stiffness_n_per_mm": 0.7}) == 0.7
    k = b3_predicted(d, reg); assert 0.03 < k < 10
    for f in d.fingers:
        for s in f.segments: s.params["material"] = "pla"
    assert b3_predicted(d, reg) > k


def test_bins_match_config():
    cfg = load_config()
    assert {k: cfg[k]["bins"] for k in BINS} == BINS
    assert [cell_index(v, cfg["b3"]["edges"]) for v in (0.05, 0.1, 0.5, 2, 50)] == [0, 1, 2, 3, 4]


# prereg item 26 (docs/decisions/2026-10-23-b2-rebin.md): the b2 edges are the 20/40/60/80 %
# quantiles of the 2,000-draw blind sample at seed 1001, rounded to 0.01. A change of the
# registry, the derive rules or b2 shifts the sample and fails these tests on purpose: before
# prereg-v1 re-run scripts/b2_rebin.py and re-pin; after it, an amendment.
# re-pinned 2026-11-04 (prereg item 30: b2 reads the built section); 4.82, 5.94, 7.42, 9.64 from 2026-10-26
B2_EDGES_PREREG = [5.57, 6.66, 7.92, 9.97]
# The blind sample of this registry (one segment family fewer than the one the prereg edges
# were drawn from): its own quantiles, and its occupancy of the prereg edges.
B2_SAMPLE_EDGES = [5.7, 6.87, 8.11, 10.29]
B2_OCCUPANCY = [359, 371, 417, 408, 445]


@pytest.fixture(scope="module")
def blind_b2():
    from biogripper.search.descriptors import blind_b2_sample
    return blind_b2_sample(2000, 1001)


def test_b2_edges_in_the_yaml_are_the_prereg_values():
    cfg = load_config()
    assert cfg["b2"]["bins"] == 5 and cfg["b2"]["edges"] == B2_EDGES_PREREG


def test_b2_edges_equal_the_blind_sample_quantiles(blind_b2):
    from biogripper.search.descriptors import quantile_edges
    assert len(blind_b2) == 2000
    assert quantile_edges(blind_b2, 5) == B2_SAMPLE_EDGES


def test_blind_sample_fills_every_b2_bin(blind_b2):
    counts = [0] * 5
    for v in blind_b2:
        counts[cell_index(v, load_config()["b2"]["edges"])] += 1
    assert counts == B2_OCCUPANCY and min(counts) > 0
    # the old edges leave bin 0 empty on the same sample (b2 > 2.9 for every draw)
    old = [0] * 5
    for v in blind_b2:
        old[cell_index(v, [2, 4, 6, 8])] += 1
    assert old == [0, 27, 464, 676, 833]


def test_quantile_edges_on_a_known_sample():
    from biogripper.search.descriptors import quantile_edges
    assert quantile_edges(list(range(101)), 5) == [20.0, 40.0, 60.0, 80.0]
    assert quantile_edges([1.0, 2.0, 3.0, 4.0, 5.0], 2) == [3.0]


# ------------------------------------------------------------------ b2 width = built section (item 30)


def _one_segment_finger(kind, params, n=4):
    from biogripper.grammar.schema import Finger
    f = Design.model_validate(FIX).fingers[0].model_copy(deep=True)
    f.segments = [Brick(type=kind, params=dict(params)) for _ in range(n)]
    return f


def test_b2_width_is_the_built_section_not_the_parameter_estimate():
    """Prereg item 30 (docs/decisions/2026-11-04-b2-built-section.md): fin_ray reads the ray's
    18 mm `width_mm`, not `base_mm`; log_spiral reads `start_mm * ratio ** index` per segment."""
    from biogripper.grammar.effective import built_section_mm, segment_params
    from biogripper.search.descriptors import b2_width_mm
    reg = load_registry()
    p = with_defaults(Brick(type="fin_ray", params={"base_mm": 40.0}), reg["fin_ray"])
    assert segment_section_mm("fin_ray", p)[0] == 40.0
    assert b2_width_mm("fin_ray", p, reg) == built_section_mm("fin_ray", p, reg)[0] < 40.0
    f = _one_segment_finger("log_spiral", {"start_mm": 18.0, "ratio": 0.8})
    ps = segment_params(f, reg)
    ws = [b2_width_mm("log_spiral", q, reg) for q in ps]
    assert ws == pytest.approx([18.0 * 0.8 ** i for i in range(len(ps))])
    assert segment_section_mm("log_spiral", ps[-1])[0] == 18.0   # the old reader ignored the index


def test_b2_on_a_design_uses_the_distal_built_width():
    from biogripper.grammar.effective import segment_params
    from biogripper.grammar.validate import chain_lengths_mm
    from biogripper.search.descriptors import b2_width_mm
    reg = load_registry(); d = Design.model_validate(FIX)
    d.fingers = [_one_segment_finger("log_spiral", {"start_mm": 18.0, "ratio": 0.8}) for _ in d.fingers]
    f = d.fingers[0]; ps = segment_params(f, reg)
    width = max(b2_width_mm("log_spiral", q, reg) for q in ps[len(ps) // 2:])
    assert b2_slenderness(d, reg) == pytest.approx(sum(chain_lengths_mm(f, reg)) / width)
    assert width == pytest.approx(18.0 * 0.8 ** 2)
