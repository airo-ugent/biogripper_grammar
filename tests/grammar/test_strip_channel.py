"""The `tpu_strip` tendon passes the route's round channel (2026-10-21,
docs/decisions/2026-10-21-strip-in-round-channel.md): its width follows the channel
(`effective.strip_section_mm`), the spool's flat drum takes that width, and the compile records
the strip section in the BOM and in channels.json; cord routes are untouched."""

import json
import math
import pathlib

import numpy as np
import pytest
import trimesh

from biogripper.compiler.cad.actuator import BASE_T_MM, TOP_T_MM
from biogripper.compiler.cad.assemble import compile_design
from biogripper.grammar import rules
from biogripper.grammar.bricks import load_registry
from biogripper.grammar.effective import (
    STRIP_PLAY_MM,
    TPU_STRIP_MM,
    brick_contexts,
    spool_context,
    strip_section_mm,
)
from biogripper.grammar.schema import Design, Provenance
from biogripper.grammar.validate import TENDON_MIN_CHANNEL, validate

REG = load_registry()
FIX = pathlib.Path("tests/fixtures/core_finger.json")
LO, HI = rules.ROUTE_CHANNEL_MM["tpu_strip"]


def test_section_values_at_the_channel_range():
    assert strip_section_mm(4.0) == (3.3, 1.5)
    assert strip_section_mm(4.5) == (3.9, 1.5)
    assert strip_section_mm(5.0) == (4.4, 1.5)
    assert strip_section_mm(7.0) == TPU_STRIP_MM                 # capped at the cards' 6 mm
    assert strip_section_mm(1.5)[0] == 0.0                       # a cord channel passes none
    assert TENDON_MIN_CHANNEL["tpu_strip"] == LO                 # the validator's floor


@pytest.mark.parametrize("ch", np.round(np.linspace(LO, HI, 21), 3))
def test_the_strip_passes_its_channel(ch):
    w, t = strip_section_mm(ch)
    assert math.hypot(w, t) + 2 * STRIP_PLAY_MM <= ch + 1e-9
    assert math.hypot(w + 0.1, t) + 2 * STRIP_PLAY_MM > ch       # the widest 0.1 mm step
    assert w >= 3.3 and round(w * 10) == pytest.approx(w * 10)


def test_spool_context_takes_the_width_from_the_channel():
    c = spool_context({"tendon": "tpu_strip", "channel_mm": 4.2})
    assert (c["pulley"], c["strip_w_mm"], c["strip_t_mm"]) == ("flat", *strip_section_mm(4.2))
    assert spool_context({"tendon": "tpu_strip"})["strip_w_mm"] == TPU_STRIP_MM[0]
    assert spool_context({"tendon": "nylon_0_7", "channel_mm": 2.0}) == {
        "tendon": "nylon_0_7", "pulley": "round"}


def test_derived_strip_spools_follow_their_route():
    rng = np.random.default_rng(1001)
    seen = 0
    for _ in range(60):
        d = rules.derive(rng, REG, "iso50", Provenance(agent="blind"), finger_count=2)
        ctx = brick_contexts(d, REG, antagonists=False)
        for f in d.fingers:
            for t in f.tendons:
                if t.route.params.get("tendon") != "tpu_strip" or t.actuator.type != "spool":
                    continue
                seen += 1
                ch = float(t.route.params["channel_mm"])
                assert ctx[id(t.actuator)]["strip_w_mm"] == strip_section_mm(ch)[0]
    assert seen > 20


def _strip_design(ch: float) -> Design:
    d = Design.model_validate_json(FIX.read_text())
    for f in d.fingers:
        for t in f.tendons:
            t.route.params.update({"tendon": "tpu_strip", "channel_mm": ch})
    return d


def test_compiled_strip_design_records_the_section(tmp_path):
    d = _strip_design(4.5)
    assert not [e for e in validate(d, REG).errors if "channel" in e or "spool" in e]
    res = compile_design(d, REG, root=tmp_path, finger=0)
    w, t = strip_section_mm(4.5)
    spool = next(p for p in res.parts if p.name == "f0_spool0")
    assert trimesh.load(spool.stl).extents[2] == pytest.approx(BASE_T_MM + w + 2 * 0.5 + TOP_T_MM, abs=0.3)
    row = next(b for b in res.bom if b.get("part") == "f0_tendon0")
    assert row["material"] == "tpu_strip" and row["section_mm"] == [w, t]
    ch = json.loads((pathlib.Path(spool.stl).parent / "channels.json").read_text())
    f0 = ch["fingers"][0]
    assert f0["strip_tendons"] == [{"tendon": 0, "channel_mm": 4.5, "section_mm": [w, t]}]
    # every segment's tendon port is the round channel the strip passes
    for seg in f0["segments"]:
        for port in seg.get("ports", []):
            if port.get("kind") == "tendon" and "diameter_mm" in port:
                assert math.hypot(w, t) + 2 * STRIP_PLAY_MM <= port["diameter_mm"] + 1e-9


def test_cord_design_carries_no_strip_record(tmp_path):
    d = Design.model_validate_json(FIX.read_text())
    res = compile_design(d, REG, root=tmp_path, finger=0)
    assert not any("section_mm" in b for b in res.bom)
    folder = pathlib.Path(res.parts[0].stl).parent
    ch = json.loads((folder / "channels.json").read_text())
    assert all("strip_tendons" not in f for f in ch["fingers"])
