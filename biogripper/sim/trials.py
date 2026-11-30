"""Real-world trial order (prereg-v1 draft section 8, Q11 decided 2026-10-23; plan Task 27).

720 trials = 6 grippers x 12 pairs x 10, in six sessions of 120. Rule (Q11): grippers
interleaved within sessions, grouped by pair, so a session changes the fixture 11 times instead
of the 110 of 119 transitions a random order gives (hardware/fixtures/README.md, "Trial
logistics"). docs/decisions/2026-10-23-trial-order-generator.md.

Construction (deterministic in `seed`, numpy `default_rng`):

- Every session holds every pair once, as one block of `trials_per * grippers / sessions` = 10
  trials; the 12 blocks of a session run in a random order (11 fixture swaps).
- Per pair, each gripper gets `trials_per // sessions` = 1 trial in every session and one more
  in `trials_per % sessions` = 4 of them, so a block holds four grippers twice and two once. The
  sessions with the extra trial follow a cyclic design (gripper position j has it in session s
  when (j - s - c_p) mod sessions < 4) with the pair offsets c_p = each of 0 to 5 twice in a
  random assignment, and the gripper positions randomly permuted. Every session then holds 20
  trials of every gripper and 40 of every family.
- Within a block (`within_block`): "grouped" (default) runs each gripper's trials of the block
  together, the grippers in a random order turned so that a block starts with the gripper the
  previous block ended with when it is present (fewest gripper changes); "shuffled" runs the
  block's 10 trials in a random order.
- Poses: per gripper and pair, the ten trials take the five approach poses (`tasks.poses`
  index 0 to 4) as two random permutations in chronological order, so `pose_rep` 0 is the
  first use of a pose and 1 the second (the pairing of the exact test, prereg Q6).

The order depends on the seed and on the position of each gripper in the list; the names are
labels. Prereg list order: the three shortlisted designs in the order of
`experiments/shortlist-approved.md`, then the Robotiq 2F-85, the DG-2F and the RM56 hand.

Q29, decided 2026-11-03 by the silence rule
(docs/decisions/2026-11-03-prereg-decisions-by-silence-2.md): each gripper's trials grouped
inside a pair block (`PREREG_WITHIN_BLOCK` = "grouped"); the gripper list order frozen as above
and in hardware/fixtures/README.md ("Trial logistics"), checked by `check_prereg_list` in the
CLI; the paired test pairs trials by (pair, pose_idx, pose_rep), not by session
(`pairing_stats`). The decided rule is the construction of 2026-10-23, so the seed-3001 order is
unchanged by it (docs/decisions/2026-11-04-registrar-pass-3.md).
"""

from __future__ import annotations

import csv
import io
import itertools
import pathlib
from typing import Annotated

import numpy as np
import typer

DEFAULT_SEED = 3001
DEFAULT_GRIPPERS = ("design_1", "design_2", "design_3", "rq85_stock", "dg2f_stock", "rm56s2b_hand")
PREREG_BASELINES = ("rq85_stock", "dg2f_stock", "rm56s2b_hand")   # list positions 4 to 6, frozen (Q29)
PREREG_WITHIN_BLOCK = "grouped"                                     # Q29, decided 2026-11-03
HAND_ON_RM75 = "rm56s2b_hand"                                       # the one gripper on the RM75 (spec 9)
WITHIN_BLOCK = ("grouped", "shuffled")
FIELDS = ("trial_id", "session", "slot", "block", "pair", "family", "task", "gripper", "repetition",
          "pose_idx", "pose_rep")


def _pairs() -> list[tuple[str, str, str]]:
    """(pair id, family, primitive) of the task set, in `tasks.load_tasks` order."""
    from biogripper.sim import tasks as T

    return [(t.id, t.family, t.primitive) for t in T.load_tasks()]


def trial_order(grippers=DEFAULT_GRIPPERS, pairs=None, trials_per: int = 10, sessions: int = 6,
                poses: int = 5, seed: int = DEFAULT_SEED, within_block: str = "grouped") -> list[dict]:
    """The trial rows in run order (fields `FIELDS`); see the module text for the rule.
    `pairs`: pair ids, or (id, family, primitive) tuples; default the twelve task pairs."""
    gs = list(grippers)
    ps = _pairs() if pairs is None else [p if isinstance(p, tuple) else (p, "", "") for p in pairs]
    ng, npair = len(gs), len(ps)
    if within_block not in WITHIN_BLOCK:
        raise ValueError(f"within_block must be one of {WITHIN_BLOCK}")
    if len(set(gs)) != ng or len({p[0] for p in ps}) != npair:
        raise ValueError("gripper and pair names must be unique")
    if ng != sessions or npair % sessions or trials_per % poses:
        raise ValueError("the cyclic design needs grippers == sessions, pairs a multiple of sessions "
                         "and trials_per a multiple of poses")
    base, extra = divmod(trials_per, sessions)
    rng = np.random.default_rng(seed)
    sigma = rng.permutation(ng)                                       # gripper -> position
    offsets = rng.permutation(np.repeat(np.arange(sessions), npair // sessions))
    pose_seq = {(g, p): np.concatenate([rng.permutation(poses) for _ in range(trials_per // poses)])
                for g in range(ng) for p in range(npair)}

    def count(g: int, p: int, s: int) -> int:
        return base + int((int(sigma[g]) - s - int(offsets[p])) % sessions < extra)

    rows: list[dict] = []
    done = {(g, p): 0 for g in range(ng) for p in range(npair)}
    for s in range(sessions):
        slot, last = 0, None
        for b, p in enumerate(rng.permutation(npair)):
            p = int(p)
            if within_block == "grouped":
                order = [int(g) for g in rng.permutation(ng) if count(int(g), p, s) > 0]
                if last in order:
                    order.remove(last)
                    order.insert(0, last)
                block = [g for g in order for _ in range(count(g, p, s))]
            else:
                block = [g for g in range(ng) for _ in range(count(g, p, s))]
                block = [block[int(i)] for i in rng.permutation(len(block))]
            for g in block:
                r = done[(g, p)]
                done[(g, p)] += 1
                slot += 1
                pid, fam, prim = ps[p]
                rows.append({"trial_id": f"T{len(rows) + 1:03d}", "session": s + 1, "slot": slot,
                             "block": b + 1, "pair": pid, "family": fam, "task": prim, "gripper": gs[g],
                             "repetition": r, "pose_idx": int(pose_seq[(g, p)][r]),
                             "pose_rep": r // poses})
            last = block[-1]
    return rows


def check_prereg_list(grippers) -> tuple[str, ...]:
    """The frozen prereg list order (Q29): six unique names, the three shortlisted designs first
    (in the order of `experiments/shortlist-approved.md`), then `PREREG_BASELINES` in that order.
    Returns the list as a tuple; raises ValueError otherwise."""
    gs = tuple(grippers)
    if len(gs) != 6 or len(set(gs)) != 6:
        raise ValueError("the prereg list has six unique grippers")
    if gs[3:] != PREREG_BASELINES or set(gs[:3]) & set(PREREG_BASELINES):
        raise ValueError(f"prereg list order: three shortlisted designs, then {', '.join(PREREG_BASELINES)}")
    return gs


def pairing_stats(rows: list[dict]) -> dict:
    """The pairing of the per-pair exact test (prereg Q6, Q29): trials pair by (pair, pose_idx,
    pose_rep) across grippers, not by session. Returns the number of keys, the trials per
    gripper and key (should be [1]), the grippers per key, and how many keys fall in one session."""
    keys: dict[tuple, list[dict]] = {}
    for r in rows:
        keys.setdefault((r["pair"], r["pose_idx"], r["pose_rep"]), []).append(r)
    per_g = {sum(1 for r in rs if r["gripper"] == g) for rs in keys.values() for g in {r["gripper"] for r in rows}}
    return {"keys": len(keys), "per_gripper_key": sorted(per_g),
            "grippers_per_key": sorted({len({r["gripper"] for r in rs}) for rs in keys.values()}),
            "keys_in_one_session": sum(len({r["session"] for r in rs}) == 1 for rs in keys.values())}


def order_csv(rows: list[dict]) -> str:
    """The order as CSV text (header `FIELDS`, "\\n" line ends): byte-identical for one seed."""
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=FIELDS, lineterminator="\n")
    w.writeheader()
    w.writerows(rows)
    return buf.getvalue()


def random_order_swaps(n_pairs: int = 12, per_pair: int = 10) -> float:
    """Expected fixture swaps of a uniformly random order of `n_pairs` x `per_pair` trials:
    (n - 1)(1 - (per_pair - 1)/(n - 1)) = 110 for 12 x 10."""
    n = n_pairs * per_pair
    return (n - 1) * (1 - (per_pair - 1) / (n - 1))


def order_stats(rows: list[dict], hand: str = HAND_ON_RM75) -> dict:
    """Per session: trials, fixture swaps (consecutive trials on different pairs), gripper
    changes, arm changes (consecutive trials where one gripper is `hand`, on the RM75, and the
    other on the UR5e; descriptive, for the pilot's change time), trials per gripper, per family
    and per pair; overall per gripper and pair."""
    out: dict = {"sessions": {}}
    for s in sorted({r["session"] for r in rows}):
        rs = [r for r in rows if r["session"] == s]
        tally = {}
        for key in ("gripper", "family", "pair"):
            c: dict[str, int] = {}
            for r in rs:
                c[r[key]] = c.get(r[key], 0) + 1
            tally[key] = dict(sorted(c.items()))
        out["sessions"][s] = {
            "trials": len(rs),
            "fixture_swaps": sum(a["pair"] != b["pair"] for a, b in itertools.pairwise(rs)),
            "gripper_changes": sum(a["gripper"] != b["gripper"] for a, b in itertools.pairwise(rs)),
            "arm_changes": sum((a["gripper"] == hand) != (b["gripper"] == hand) for a, b in itertools.pairwise(rs)),
            **{f"per_{k}": v for k, v in tally.items()}}
    gp: dict[tuple[str, str], int] = {}
    for r in rows:
        gp[(r["gripper"], r["pair"])] = gp.get((r["gripper"], r["pair"]), 0) + 1
    out["per_gripper_pair"] = sorted(set(gp.values()))
    out["trials"] = len(rows)
    return out


app = typer.Typer(no_args_is_help=True, help="Real-world trials: run order (plan Task 27).")


@app.command("order")
def order_cmd(
    out: Annotated[pathlib.Path, typer.Option("--out", help="CSV to write")],
    seed: Annotated[int, typer.Option(help="prereg-v1: 3001")] = DEFAULT_SEED,
    gripper: Annotated[list[str] | None, typer.Option(
        "--gripper", help="six gripper names in prereg list order (default: design_1 to design_3, "
        "rq85_stock, dg2f_stock, rm56s2b_hand)")] = None,
    within_block: Annotated[str, typer.Option("--within-block", help="grouped (prereg, Q29) | shuffled")] = PREREG_WITHIN_BLOCK,
) -> None:
    """Write the trial order CSV and print the per-session swap and balance numbers."""
    try:
        gs = check_prereg_list(gripper) if gripper else DEFAULT_GRIPPERS
    except ValueError as e:
        raise typer.BadParameter(str(e), param_hint="--gripper") from e
    if within_block != PREREG_WITHIN_BLOCK:
        typer.echo(f"note: --within-block {within_block} is not the pre-registered order (Q29: grouped)")
    rows = trial_order(gs, seed=seed, within_block=within_block)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(order_csv(rows).encode())
    st = order_stats(rows)
    typer.echo(f"{st['trials']} trials -> {out}; trials per gripper and pair {st['per_gripper_pair']}")
    for s, v in st["sessions"].items():
        typer.echo(f"session {s}: {v['trials']} trials, fixture swaps {v['fixture_swaps']} "
                   f"(random order {random_order_swaps():.0f}), gripper changes {v['gripper_changes']}, "
                   f"arm changes {v['arm_changes']}, "
                   f"per gripper {sorted(set(v['per_gripper'].values()))}, per family {v['per_family']}")
    pa = pairing_stats(rows)
    typer.echo(f"pairing by (pair, pose, repetition): {pa['keys']} keys, {pa['grippers_per_key']} grippers "
               f"each, {pa['per_gripper_key']} trial per gripper; {pa['keys_in_one_session']} keys in one session")
