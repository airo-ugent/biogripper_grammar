from biogripper.grammar.bricks import load_registry
from biogripper.grammar.rules import segment_families
from biogripper.grammar.sampler import sample_blind
from biogripper.grammar.validate import validate


def test_blind_yields_n_valid_unique():
    reg = load_registry()
    ds = sample_blind(20, seed=1001, reg=reg)
    assert len(ds) == 20 and len({d.design_id for d in ds}) == 20
    assert all(validate(d, reg).ok and d.provenance.agent == "blind" for d in ds)
    assert sample_blind.rejected >= 0


def test_blind_covers_all_segment_families():
    reg = load_registry(); reg["dxl_joint"].status = "available"
    ds = sample_blind(150, seed=1002, reg=reg)
    used = {f.segments[0].type for d in ds for f in d.fingers}
    assert used == set(segment_families(reg))
    assert "dxl_joint" in used


def test_blind_draws_the_morphology_classes_uniformly():
    from collections import Counter

    from biogripper.search.descriptors import b1_class

    reg = load_registry()
    ds = sample_blind(60, seed=1003, reg=reg)
    mix = Counter(b1_class(d) % 3 for d in ds)           # 0 finger set, 1 two-finger, 2 three-finger
    assert set(mix) == {0, 1, 2} and min(mix.values()) >= 10, mix
    assert all(len(d.fingers) == 2 for d in ds if d.mount.type == "rq85_finger")
