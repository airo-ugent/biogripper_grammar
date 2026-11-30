import numpy as np

from biogripper.grammar.bricks import check_params, load_registry
from biogripper.grammar.rules import crossover, derive, mutate
from biogripper.grammar.schema import Provenance


def test_derive_respects_mount_rule():
    reg = load_registry(); rng = np.random.default_rng(0)
    d = derive(rng, reg, "rq85_finger", Provenance(agent="blind"))
    assert d.hub is None and 1 <= len(d.fingers) <= 2
    e = derive(rng, reg, "iso50", Provenance(agent="blind"))
    assert e.hub is not None and len(e.fingers) == e.hub.params["finger_count"]


def test_derive_never_uses_pending_bricks():
    reg = load_registry(); rng = np.random.default_rng(1)
    for _ in range(50):
        d = derive(rng, reg, "iso50", Provenance(agent="blind"))
        assert all(s.type not in {"dg2f_tip", "dxl_joint"} for f in d.fingers for s in f.segments)
        assert all(f.tip.type != "pad_bristle" for f in d.fingers)      # template
        assert d.wrist is None or d.wrist.type != "dxl_wrist"


def test_derived_params_inside_ranges():
    reg = load_registry(); rng = np.random.default_rng(5)
    for _ in range(50):
        d = derive(rng, reg, "iso50", Provenance(agent="blind"))
        for f in d.fingers:
            for b in [f.root, f.tip, *f.segments, *f.locks]:
                assert check_params(b, reg[b.type]) == []


def test_mutate_changes_something_and_tracks_parent():
    reg = load_registry(); rng = np.random.default_rng(2)
    d = derive(rng, reg, "iso50", Provenance(agent="map_elites"))
    for _ in range(30):
        m = mutate(d, rng, reg)
        assert m.design_id != d.design_id and m.provenance.parent == d.design_id
        assert m.provenance.agent == "map_elites"


def test_dxl_joint_finger_needs_no_tendon_and_wrist_is_sampled():
    reg = load_registry(); rng = np.random.default_rng(4)
    for name in ["dxl_joint", "dxl_wrist", "wrist"]: reg[name].status = "available"
    ds = [derive(rng, reg, "iso50", Provenance(agent="blind")) for _ in range(200)]
    assert any(d.wrist is not None for d in ds)
    assert any(f.segments[0].type == "dxl_joint" for d in ds for f in d.fingers)
    for d in ds:
        for f in d.fingers:
            if f.segments[0].type == "dxl_joint": assert f.tendons == []


def test_crossover_swaps_a_finger():
    reg = load_registry(); rng = np.random.default_rng(3)
    a = derive(rng, reg, "iso50", Provenance(agent="map_elites")); b = derive(rng, reg, "iso50", Provenance(agent="map_elites"))
    c = crossover(a, b, rng)
    assert len(c.fingers) == len(a.fingers) and c.provenance.parent == a.design_id
    assert any(f == g for f in c.fingers for g in b.fingers)


def test_wrist_slot_reads_the_registry_and_skips_templates():
    from biogripper.grammar.bricks import wrist_kind
    from biogripper.grammar.rules import wrist_bricks
    reg = load_registry()
    names = ["wrist", "dxl_wrist", "wrist_cross_flexure", "wrist_waterbomb"]
    assert set(names) <= {n for n, s in reg.items() if s.family == "wrist"}
    assert [wrist_kind(reg[n]) for n in names] == ["tendon", "servo", "passive", "passive"]
    assert not {"wrist_cross_flexure", "wrist_waterbomb"} & set(wrist_bricks(reg))
    for name in ["dxl_wrist", "wrist"]: reg[name].status = "available"
    rng = np.random.default_rng(7)
    seen = set()
    for _ in range(200):
        d = derive(rng, reg, "iso50", Provenance(agent="blind"))
        for _ in range(3):
            d = mutate(d, rng, reg)
        if d.wrist is not None:
            seen.add(d.wrist.type)
    assert seen and all(reg[w].status != "template" for w in seen)
    reg["wrist_cross_flexure"].status = "available"     # joins once it is available
    assert "wrist_cross_flexure" in wrist_bricks(reg)
