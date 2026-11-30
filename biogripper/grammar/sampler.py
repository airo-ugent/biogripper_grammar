"""Blind sampler: uniform derivations from the grammar, valid and unique designs only.

Each draw first picks the b1 morphology class uniformly among those the given mounts allow
(finger set on a host gripper, complete two-finger, complete three-finger; D5's first archive
axis), then derives the rest of the tree for that class. So the blind arm covers the classes
by construction; the wrist half of b1 is drawn inside `derive`.
"""

from __future__ import annotations

from collections.abc import Iterator

import numpy as np

from .rules import FINGER_MOUNTS, derive
from .schema import Design, Provenance
from .validate import validate

CLASSES = ("finger_set", "two_finger", "three_finger")


def classes_for(mounts) -> list[tuple[str, list[str], int | None]]:
    """(class, mounts of that class, finger count) for the classes the mounts allow."""
    host = [m for m in mounts if m in FINGER_MOUNTS]
    complete = [m for m in mounts if m not in FINGER_MOUNTS]
    out = []
    if host:
        out.append(("finger_set", host, None))
    if complete:
        out += [("two_finger", complete, 2), ("three_finger", complete, 3)]
    return out


def blind_stream(seed: int, reg, mounts=("iso50", "rq85_finger"), library: set[str] | None = None,
                 max_draws: int | None = None, on_reject=None, seen: set[str] | None = None) -> Iterator[Design]:
    """Endless stream of valid, unique blind designs; `sample_blind(n, seed)` is its first `n`.

    `on_reject(kind)` is called for every redrawn derivation, kind "validation" (a validator
    failed) or "duplicate" (design_id already drawn, or in `seen`, which the stream also
    extends). After `max_draws` rejected draws in total the stream raises RuntimeError.
    """
    rng = np.random.default_rng(seed)
    classes = classes_for(mounts)
    seen = set() if seen is None else seen
    rejected = n_out = 0
    while True:
        _, ms, k = classes[int(rng.integers(len(classes)))]
        while True:   # redraw inside the class, so rejections do not skew the class mix
            if max_draws is not None and rejected >= max_draws:
                raise RuntimeError(f"sample_blind: {rejected} rejected draws for {n_out} designs")
            mount = ms[int(rng.integers(len(ms)))]
            d = derive(rng, reg, mount, Provenance(agent="blind"), finger_count=k)
            if d.design_id in seen:
                kind = "duplicate"
            elif validate(d, reg, library=library).ok:
                break
            else:
                kind = "validation"
            rejected += 1
            if on_reject is not None:
                on_reject(kind)
        seen.add(d.design_id)
        n_out += 1
        yield d


def sample_blind(n: int, seed: int, reg, mounts=("iso50", "rq85_finger"), library: set[str] | None = None,
                 max_draws: int | None = None) -> list[Design]:
    """`n` valid, unique designs; rejected draws are counted in `sample_blind.rejected`."""
    counts = {"validation": 0, "duplicate": 0}
    # the blind validity rate was 2.6 % per derivation on 2026-10-20 (template geometry checks
    # rejected most parameter draws) and is 100 % of 2000 (seed 1001) since the parameter couplings
    # in `rules.derive` (docs/decisions/2026-10-20-parameter-ranges.md,
    # experiments/archive/range-validity-2026-10-20.md); the guard against an endless loop stays
    # generous, 20,000 plus 5,000 per design, for registries with new bricks not yet coupled
    limit = max_draws if max_draws is not None else 20_000 + 5_000 * max(n, 1)
    stream = blind_stream(seed, reg, mounts, library, max_draws=limit,
                          on_reject=lambda kind: counts.__setitem__(kind, counts[kind] + 1))
    out = [next(stream) for _ in range(n)]
    sample_blind.rejected = counts["validation"] + counts["duplicate"]
    return out


sample_blind.rejected = 0
