"""Retired bricks (status `unavailable`, docs/decisions/2026-11-14-retire-waterbomb-miura.md):
`wrist_waterbomb` and `pad_miura` keep their YAML, template and MJCF hook so old design_ids
compile, and every path that offers bricks to a search or a round leaves them out."""

import numpy as np

from biogripper.agents.swarm import library_summary
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.rules import derive, mutate, segment_families, wrist_bricks
from biogripper.grammar.schema import Provenance
from biogripper.search.brick_qd import qd_families

RETIRED = {"wrist_waterbomb", "pad_miura"}


def test_retired_bricks_carry_status_reason_and_template():
    reg = load_registry()
    for name in RETIRED:
        spec = reg[name]
        assert spec.status == "unavailable", name
        assert spec.model_extra["reason"].startswith("no biological source (2026-11-14"), name
        assert spec.cad and spec.mjcf, name           # still compiles and still has an MJCF hook


def test_retired_bricks_are_offered_nowhere():
    reg = load_registry()
    # the Qwen workers' library summary, the per-brick QD (`bricks qd --all`), the samplers
    assert not RETIRED & {r["name"] for r in library_summary(reg)}
    assert not RETIRED & set(qd_families(reg)) and not RETIRED & set(qd_families(reg, include_pending=True))
    assert not RETIRED & set(wrist_bricks(reg)) and not RETIRED & set(segment_families(reg))
    # even with every other wrist and the template tips usable, derive and mutate never draw them
    reg = {k: (v.model_copy(update={"status": "available"}) if v.status == "template" else v)
           for k, v in reg.items()}
    for n in ("dxl_wrist", "dxl_joint"):
        reg[n] = reg[n].model_copy(update={"status": "available"})
    rng = np.random.default_rng(20261114)
    seen = set()
    for _ in range(150):
        d = derive(rng, reg, "iso50", Provenance(agent="blind"))
        for _ in range(2):
            d = mutate(d, rng, reg)
        seen |= {f.tip.type for f in d.fingers if f.tip is not None}
        if d.wrist is not None:
            seen.add(d.wrist.type)
    assert seen and not RETIRED & seen, seen
