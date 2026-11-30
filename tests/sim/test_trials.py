"""Trial order (prereg Q11, docs/decisions/2026-10-23-trial-order-generator.md)."""

import collections
import hashlib
import itertools

import pytest
from typer.testing import CliRunner

from biogripper.cli import app
from biogripper.sim import trials as TR

PAIRS = ["S1", "S2", "S3", "S4", "I1", "I2", "I3", "I4", "M1", "M2", "M3", "M4"]


@pytest.fixture(scope="module")
def rows():
    return TR.trial_order(seed=3001)


def test_720_trials_complete_and_balanced(rows):
    """Six grippers x 12 pairs x 10 (prereg section 8); every session 120 trials, 20 per
    gripper, 10 per pair, 40 per family (the FIX session of 40 + 40 + 40)."""
    assert len(rows) == 720 and [r["trial_id"] for r in rows] == [f"T{i:03d}" for i in range(1, 721)]
    gp = collections.Counter((r["gripper"], r["pair"]) for r in rows)
    assert set(gp) == {(g, p) for g in TR.DEFAULT_GRIPPERS for p in PAIRS} and set(gp.values()) == {10}
    st = TR.order_stats(rows)
    assert sorted(st["sessions"]) == [1, 2, 3, 4, 5, 6]
    for v in st["sessions"].values():
        assert v["trials"] == 120
        assert set(v["per_gripper"].values()) == {20} and len(v["per_gripper"]) == 6
        assert set(v["per_pair"].values()) == {10} and len(v["per_pair"]) == 12
        assert v["per_family"] == {"instrument": 40, "media": 40, "surface": 40}
    # per pair and session a gripper runs once or twice: interleaved, never blocked by session
    gps = collections.Counter((r["gripper"], r["pair"], r["session"]) for r in rows)
    assert set(gps.values()) == {1, 2} and len(gps) == 6 * 12 * 6


def test_fixture_swaps_11_per_session_against_110(rows):
    """Grouped by pair: 11 fixture swaps per session, against 110 of 119 transitions for a
    random order (hardware/fixtures/README.md, prereg section 8)."""
    st = TR.order_stats(rows)
    assert [v["fixture_swaps"] for v in st["sessions"].values()] == [11] * 6
    assert TR.random_order_swaps() == pytest.approx(110.0)
    # one contiguous block per pair and session
    for s in range(1, 7):
        seq = [r["pair"] for r in rows if r["session"] == s]
        runs = [p for i, p in enumerate(seq) if i == 0 or seq[i - 1] != p]
        assert sorted(runs) == sorted(PAIRS)
    # grouped within the block: one run per gripper per block, chained across blocks
    assert [v["gripper_changes"] for v in st["sessions"].values()] == [60] * 6


def test_poses_twice_each_in_order(rows):
    """Per gripper and pair the ten trials take poses 0 to 4 twice; pose_rep 0 is the first use,
    repetition counts 0 to 9 in run order."""
    seen = collections.defaultdict(list)
    for r in rows:
        seen[(r["gripper"], r["pair"])].append(r)
    for rs in seen.values():
        assert [r["repetition"] for r in rs] == list(range(10))
        assert sorted((r["pose_idx"], r["pose_rep"]) for r in rs) == [(k, j) for k in range(5) for j in range(2)]
        assert all(r["pose_rep"] == (0 if r["repetition"] < 5 else 1) for r in rs)


def test_csv_byte_identical_and_seed_dependent(tmp_path):
    a, b = TR.order_csv(TR.trial_order(seed=3001)), TR.order_csv(TR.trial_order(seed=3001))
    assert a.encode() == b.encode()
    assert a.splitlines()[0] == ",".join(TR.FIELDS)
    assert TR.order_csv(TR.trial_order(seed=3002)) != a
    # the prereg order (seed 3001, default names, grouped): pinned
    assert hashlib.sha256(a.encode()).hexdigest().startswith("a8a2dbccae5dfac9")
    # the CLI writes the same bytes twice
    runner = CliRunner()
    outs = []
    for name in ("a.csv", "b.csv"):
        res = runner.invoke(app, ["trials", "order", "--seed", "3001", "--out", str(tmp_path / name)])
        assert res.exit_code == 0, res.output
        assert "fixture swaps 11" in res.output
        outs.append((tmp_path / name).read_bytes())
    assert outs[0] == outs[1] == a.encode()


def test_shuffled_blocks_keep_the_balance():
    rows = TR.trial_order(seed=3001, within_block="shuffled")
    st = TR.order_stats(rows)
    assert [v["fixture_swaps"] for v in st["sessions"].values()] == [11] * 6
    assert all(set(v["per_gripper"].values()) == {20} for v in st["sessions"].values())
    assert st["per_gripper_pair"] == [10]


def test_names_are_labels_and_bad_shapes_fail():
    g = ["a", "b", "c", "d", "e", "f"]
    rows = TR.trial_order(g, seed=3001)
    default = TR.trial_order(seed=3001)
    m = dict(zip(TR.DEFAULT_GRIPPERS, g, strict=True))
    assert [m[r["gripper"]] for r in default] == [r["gripper"] for r in rows]
    with pytest.raises(ValueError):
        TR.trial_order(g[:5])
    with pytest.raises(ValueError):
        TR.trial_order(g, within_block="random")


# Q29, decided 2026-11-03 (docs/decisions/2026-11-03-prereg-decisions-by-silence-2.md);
# numbers in docs/decisions/2026-11-04-registrar-pass-3.md.

def test_q29_grouped_is_the_prereg_order_and_unchanged(rows):
    """Each gripper's trials grouped inside its pair block: one run per gripper per block, the
    default and the CLI default; the seed-3001 order of 2026-10-23 is kept (sha above)."""
    assert TR.PREREG_WITHIN_BLOCK == "grouped"
    for (s, b), rs in itertools.groupby(rows, key=lambda r: (r["session"], r["block"])):
        seq = [r["gripper"] for r in rs]
        runs = [g for i, g in enumerate(seq) if i == 0 or seq[i - 1] != g]
        assert len(runs) == len(set(runs)) == 6, (s, b)
    st = TR.order_stats(rows)
    # 12 blocks x 5 changes inside, 0 between (chained): the minimum under the pair blocks
    assert [v["gripper_changes"] for v in st["sessions"].values()] == [60] * 6
    assert [v["fixture_swaps"] for v in st["sessions"].values()] == [11] * 6
    # descriptive: changes between the UR5e and the RM75 (the RM56 hand), for the pilot
    assert [v["arm_changes"] for v in st["sessions"].values()] == [17, 16, 17, 18, 19, 22]


def test_q29_frozen_list_order():
    assert TR.check_prereg_list(TR.DEFAULT_GRIPPERS) == TR.DEFAULT_GRIPPERS
    assert TR.DEFAULT_GRIPPERS[3:] == TR.PREREG_BASELINES == ("rq85_stock", "dg2f_stock", "rm56s2b_hand")
    ok = ("dsg_a", "dsg_b", "dsg_c", *TR.PREREG_BASELINES)
    assert TR.check_prereg_list(ok) == ok
    for bad in [("dsg_a", "dsg_b", "dsg_c", "dg2f_stock", "rq85_stock", "rm56s2b_hand"),
                ("rq85_stock", "dsg_b", "dsg_c", "dsg_a", "dg2f_stock", "rm56s2b_hand"),
                ok[:5], ("dsg_a", "dsg_a", "dsg_c", *TR.PREREG_BASELINES)]:
        with pytest.raises(ValueError):
            TR.check_prereg_list(bad)
    runner = CliRunner()
    swapped = ("dsg_a", "dsg_b", "dsg_c", "dg2f_stock", "rq85_stock", "rm56s2b_hand")
    args = [a for g in swapped for a in ("--gripper", g)]
    res = runner.invoke(app, ["trials", "order", "--out", "/dev/null", *args])
    assert res.exit_code != 0


def test_q29_pairing_by_pose_and_repetition_not_session(rows):
    """Every (pair, pose_idx, pose_rep) holds one trial of each of the six grippers: 12 x 5 x 2 =
    120 keys; the pairing does not need a shared session (1 key of 120 falls in one session)."""
    pa = TR.pairing_stats(rows)
    assert pa == {"keys": 120, "per_gripper_key": [1], "grippers_per_key": [6], "keys_in_one_session": 1}
