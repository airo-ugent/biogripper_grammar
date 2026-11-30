"""tip_bistable rests on its crown by design (docs/decisions/2026-10-20-tip-template-fixes.md,
item 3): the crown pad stands proud of the end blocks for every parameter set, before and after
the leaf inverts, so the brick carries `bench: {pitch_holdoff: exempt}` with a reason."""

import pytest
from build123d import Axis

from biogripper.compiler.cad.base import load_cad
from biogripper.grammar.bricks import load_registry

REG = load_registry()
SPEC = REG["tip_bistable"]


@pytest.mark.parametrize("snap_n", [1, 4, 10])
@pytest.mark.parametrize("material", ["tpu95a", "petg"])
@pytest.mark.parametrize("frame", ["none", "pla", "petg"])
def test_crown_stands_proud_of_the_end_blocks(snap_n, material, frame):
    p = {"snap_n": snap_n, "material": material, "frame": frame}
    part = load_cad(SPEC).build(p)
    L, H = 18.0, 10.0
    block = max(2 * 2.2, 0.2 * L)
    rise = 0.08 * (L - 2 * block)
    assert part.bounding_box().max.Z == pytest.approx(H / 2, abs=1e-3)
    # the highest faces over the end blocks sit pad (1.5 mm) + rise under the crown pad
    tops = [f.center().Z for f in part.faces().filter_by(Axis.Z)
            if abs(f.center().X) > L / 2 - block / 2 - 0.5]
    assert max(tops) == pytest.approx(H / 2 - 1.5 - rise, abs=1e-3)
    assert 1.5 - rise > 0.5          # still proud after the leaf inverts (crown at -rise)


def test_yaml_declares_the_holdoff_exemption_with_a_reason():
    bench = getattr(SPEC, "bench", None) or {}
    assert bench.get("pitch_holdoff") == "exempt"
    assert "crown" in bench.get("reason", "") and "proud" in bench["reason"]
    others = [n for n, s in REG.items() if (getattr(s, "bench", None) or {}).get("pitch_holdoff")]
    assert others == ["tip_bistable"]
    # no parameter moves the blocks; `frame` (2026-10-21) splits them off, same footprint
    assert set(SPEC.params) == {"snap_n", "material", "frame"}
