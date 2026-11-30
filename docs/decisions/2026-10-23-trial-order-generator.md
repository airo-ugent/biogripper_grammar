# 2026-10-23: trial order generator (prereg item 11)

Sim-engineer (Opus), implementing item 11 of `docs/decisions/2026-10-23-prereg-decisions-by-silence.md`
("interleaved within sessions, grouped by pair; fixture swaps 110 to 11") and section 15 item 15
of `experiments/prereg/prereg-v1-draft.md`. No `trial_order` existed under `biogripper/`; this
adds it. No Qwen, no Slack.

## Code

- `biogripper/sim/trials.py`: `trial_order(grippers, pairs, trials_per=10, sessions=6, poses=5,
  seed=3001, within_block="grouped")`, `order_csv`, `order_stats`, `random_order_swaps`; typer
  app wired as `biogripper trials order --seed 3001 --out <csv> [--gripper g x6]
  [--within-block grouped|shuffled]`. Plan Task 27 named `biogripper/trials/order.py`; the
  dispatch put it under `biogripper/sim/`, with the plan's signature and the plan's columns plus
  the pair, block and pose repetition. `sheet`, `coverage` and `rater-sample` are not written.
- CSV columns: `trial_id` (T001 to T720 in run order), `session` (1 to 6), `slot` (1 to 120),
  `block` (1 to 12, one per pair), `pair` (S1 to M4), `family`, `task` (the primitive: wipe,
  brush_pass, pick_place), `gripper`, `repetition` (0 to 9 per gripper and pair, in run order),
  `pose_idx` (0 to 4, `tasks.poses`), `pose_rep` (0 first use of the pose, 1 second).

## Rule as implemented

720 = 6 grippers x 12 pairs x 10, six sessions of 120 (prereg section 8). Every session runs
each pair once as a block of 10 trials, the 12 blocks in a random order. Per pair, each gripper
runs 1 trial in every session plus 1 more in 4 of the 6 (cyclic design over the gripper
positions with each pair's offset; offsets 0 to 5 each used twice, randomly assigned; gripper
positions randomly permuted). Within a block each gripper's trials run together, grippers in a
random order, turned so the block starts with the previous block's last gripper when present.
Poses: per gripper and pair two random permutations of 0 to 4 in run order. All draws from
`numpy.random.default_rng(3001)` in a fixed sequence.

## Numbers (seed 3001, default gripper names, `grouped`)

| Session | Trials | Fixture swaps | Random order (expected) | Gripper changes | Per gripper | Surface / instrument / media |
|---|---|---|---|---|---|---|
| 1 to 6 (each) | 120 | 11 | 110 | 60 | 20 each of 6 | 40 / 40 / 40 |

Total fixture swaps 66 against 660 for six random sessions. Per gripper and pair: 10 trials
over the six sessions as 2, 2, 2, 2, 1, 1; in every session each gripper runs 2 trials on 8
pairs and 1 on 4. Per gripper and pair, poses 0 to 4 twice each. Session 1 block order: M3, S4,
S1, S3, M4, I3, M1, I4, S2, M2, I2, I1. CSV sha256 a8a2dbccae5dfac963e28ba91e257682346959fcc4a694e7ee77e197f8cac65d,
byte-identical over two runs and through the CLI. With `--within-block shuffled` the swaps and the
balance are the same and gripper changes are 106 to 114 per session.

The order depends on the seed and the position of each gripper in the list; names are labels.
The list order to pre-register: the three shortlisted designs in the order of
`experiments/shortlist-approved.md`, then rq85_stock, dg2f_stock, rm56s2b_hand.

## Not settled by the record

- Gripper changes. The decided rule counts fixture swaps only. Interleaving puts 60 gripper
  changes in a session (grouped within a block; 106 to 114 if shuffled), against 0 when a
  session holds one gripper. No gripper change time is on record (FIX gives fixture swaps only,
  15 to 30 s). The RM56 hand is on the RM75, so a change to or from it is an arm change at the
  work position. The registrar and Raman should time a change in the pilot; at 1 min a session
  gains about an hour.
- Within-block order. "grouped" is the default here because it minimises gripper changes; the
  record does not say whether grippers should alternate trial by trial inside a block. One flag
  switches it.
- Pose pairing across grippers (prereg Q6, exact McNemar by pose and repetition): a given
  (pose, repetition) runs in different sessions for different grippers; the pairing does not
  hold session constant.
- `hardware/fixtures/README.md` "Trial logistics" still describes the order as a proposal ("not
  proposed here"); its owner can point it here.

## Tests

`tests/sim/test_trials.py` (6): 720 rows, 10 per gripper and pair, 120 per session with 20 per
gripper, 10 per pair and 40 per family, 1 or 2 per gripper, pair and session; 11 fixture swaps
per session and 110 for the random reference, one block per pair, 60 gripper changes; poses twice
each in run order; CSV byte-identical over two runs and through the CLI, sha pinned, another seed
differs; the shuffled variant keeps the balance; names are labels; bad shapes raise.
