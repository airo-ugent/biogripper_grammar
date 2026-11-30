# 2026-10-21: wrist parts, brass inserts and spool servos on the MJCF bodies

Sim-engineer (Opus), orchestrator dispatch of 2026-10-21 (item 3), closing "Wrist parts are not
mapped (box estimate); brass inserts and the spool servos are not on any body" in
`docs/research/2026-10-20-mjcf-masses.md`. Code: `biogripper/compiler/mjcf/build_mjcf.py`
(`body_masses`, `compile_masses`, the wrist bodies), `biogripper/sim/runner.py` (passes the BOM).
Script: `scripts/wrist_mass_protocol.py`; results: `experiments/sim/2026-10-21-wrist-masses/protocol.json`.
No bench or archive change: the benches' `bench_masses` map no wrist and no BOM.

## Mapping

Compiled wrist parts (`wrist_<suffix>`), as the finger parts are mapped (a part on the body it
moves with; a part that flexes across a joint half on each side, as the rolling_contact bands):

| Wrist | `mount` | half `mount`, half `w_seg0` | `w_seg{j}` |
|---|---|---|---|
| `wrist_cross_flexure` | `disk0` | `blades0` (across hinge 0) | `disk1`, `blades1`, `disk2` on `w_seg0` (the MJCF's one passive body carries both hinges) |
| `wrist_waterbomb`, `wrist_buckle_ring` | `disk0` | `ring` | `disk1` on `w_seg0` |
| `dxl_wrist` | `housing` (base ring and servo pocket) and the servo | | `output` on `w_seg0` |
| tendon `wrist` | `ring` | | `seg{jj}` on `w_seg{j}`, `plate` on the last segment |

With the compile's BOM (`body_masses(parts, bom)`; `compile_masses` reads it from compile.json;
the runner passes `res.bom`):

- Brass inserts (`heat_set_insert_m3`, mass per insert = row mass / qty, 0.3 g): 4 for the hub
  pattern and 2 per finger root in the palm (`hub`), or 2 per root in `f{i}_root` without a palm;
  4 in the wrist's mount-side disk or ring (`mount`); for a cross flexure with PETG or PLA blades
  2 per foot, axis 0's mount-side foot on `mount` and its other foot and axis 1's two feet on
  `w_seg0` (the kit rule of `effective.insert_count`, `wrist_inserts`). Inserts the rule does not
  place go to `_unplaced` (none on the six designs below).
- Servos: the spool servos (`f{i}_servo{k}`) and the coupler's (`hub_coupler_servo`) on `hub`
  (the palm's bay); the `dxl_wrist` servo (`wrist_servo`) on `mount` with the housing, and
  `w_seg0` then carries the output ring alone (before: servo + 10 g on `w_seg0`). `dxl_joint`
  servos stay as they were (the builder adds the servo model's mass to the segment).
- Not mapped: tendons (0.5 g rows), pins and dowels. The coupler's printed parts (`hub_coupler_*`)
  now go on `hub` (they fell in `_unplaced` before).
- The passive and tendon wrist geoms take the mapped mass (`mass=`) like the finger geoms; without
  a map the XML is unchanged (24 of 24 fixture builds sha256-identical).

## Mass change (MJCF body masses, g; "before" = the 2026-10-20 mapping, compiled parts without wrist and BOM)

Fixture a460bbd39fbb and the same three-finger design with each wrist at its YAML defaults
(status errors only: `wrist_cross_flexure` and `wrist_waterbomb` are `template`, `dxl_wrist`
`pending_drawing`; geometry valid). After = compile `mass_g` (parts and inserts) + servos, on
every design.

| Design | wrist | mount | w_seg0 | w_seg1 | hub | gripper |
|---|---|---|---|---|---|---|
| a460bbd39fbb | none | 12.6 -> 12.6 | | | 36.1 -> 93.1 | 117.7 -> 174.7 (+57.0) |
| 036dab8f3e31 | wrist_cross_flexure | 12.6 -> 25.8 | 56.5 -> 22.3 | | 36.1 -> 93.1 | 174.2 -> 210.2 (+36.0) |
| 10641e5e5b59 | wrist_waterbomb | 12.6 -> 33.0 | 53.7 -> 16.6 | | 36.1 -> 93.1 | 171.4 -> 211.7 (+40.3) |
| 580697d4e175 | wrist_buckle_ring | 12.6 -> 31.5 | 40.5 -> 15.7 | | 36.1 -> 93.1 | 158.2 -> 209.3 (+51.1) |
| 47fa39ef7d69 | dxl_wrist | 12.6 -> 45.8 | 28.0 -> 8.3 | | 36.1 -> 93.1 | 145.7 -> 216.1 (+70.4) |
| 93ee3523edbc | wrist (tendon) | 12.6 -> 21.7 | 2.6 -> 2.4 | 2.6 -> 16.1 | 36.1 -> 93.1 | 122.8 -> 202.3 (+79.5) |

The hub gains 57.0 g on every design: three XL330-M288 spool servos (54.0 g) and the palm's 10
inserts (3.0 g). The passive wrists' box estimate (a full disk at 0.25 of the density) put 40 to
57 g on the moving body; the compiled parts put 16 to 22 g there and 13 to 20 g on the mount.

## Protocol smoke (S1 and I1, 5 poses, own g* per state; the 2026-10-20 mass report's run)

`scripts/wrist_mass_protocol.py --build <compile parent> --jobs 12`:

| Design | g* | F at g* (N) | b3 (N/mm) | S1 success | S1 peak (N) | I1 success | I1 peak (N) |
|---|---|---|---|---|---|---|---|
| a460bbd39fbb | 0.5469 -> 0.5469 | 10.05 -> 10.08 | 0.100 -> 0.100 | 0/5 -> 0/5 | 8.8-10.1 -> 8.2-10.1 | 0/5 -> 0/5 | 10.4-11.3 -> 10.4-11.1 |
| 036dab8f3e31 | 0.5469 -> 0.5469 | 10.08 -> 10.10 | 0.100 -> 0.100 | 0/5 -> 0/5 | 9.9-10.9 -> 9.9-11.1 | 0/5 -> 0/5 | 10.4-10.6 -> 10.3-10.9 |
| 10641e5e5b59 | 0.5469 -> 0.5469 | 10.05 -> 10.06 | 0.100 -> 0.100 | 0/5 -> 0/5 | 9.9-11.3 -> 9.5-10.2 | 0/5 -> 0/5 | 10.4-10.6 -> 10.3-10.8 |
| 580697d4e175 | 0.5469 -> 0.5469 | 10.07 -> 10.10 | 0.100 -> 0.100 | 0/5 -> 0/5 | 9.2-10.1 -> 9.2-9.8 | 0/5 -> 0/5 | 10.4-10.9 -> 10.4-10.9 |
| 47fa39ef7d69 | 0.5469 -> 0.5469 | 10.07 -> 10.10 | 0.100 -> 0.100 | 0/5 -> 0/5 | 9.3-10.2 -> 9.2-10.6 | 0/5 -> 0/5 | 10.4-11.4 -> 10.4-11.0 |
| 93ee3523edbc | 0.5469 -> 0.5469 | 10.05 -> 10.09 | 0.100 -> 0.100 | 0/5 -> 0/5 | 8.9-15.0 -> 10.1-14.4 | 0/5 -> 0/5 | 10.4-10.5 -> 10.4-10.5 |

No S1 or I1 outcome moves on any of the six designs; quality and S1 coverage are unchanged on
every trial; peaks move by at most 2.1 N (tendon wrist, S1). The "before" row of the fixture
reproduces the 2026-10-20 report's compiled row (g* 0.5469, 10.05 N, S1 peaks 8.8 to 10.1 N, I1
10.4 to 11.3 N). The check is weak in one respect: the fixture fails S1 and I1 at every pose in
both states, so a success that turns on the hand's mass cannot show here. The hand gains 36 to
80 g in all; the UR5e holds the flange on its position servos, and the force target g* does not
move on any design.

## Tests

`tests/mjcf/test_wrist_masses.py` (8): the passive, dxl and tendon wrist part mapping; the inserts
with and without a palm, cross-flexure feet for PETG and TPU blades, spool and coupler servos on
the hub, a `dxl_joint` servo row left to the builder, the `dxl_wrist` servo on the mount, the
unplaced remainder; the passive wrist body, the tendon wrist segments and the `dxl_wrist` body
take the mapped mass (the servo stays on `w_seg0` when no BOM placed it on the mount).
`tests/mjcf/test_part_masses.py`: `wrist_housing` now maps to `mount` (was `_unplaced`).

## Open

- `experiments/calibration/first-finger-sim-curl.*` is unchanged (single finger, root fixed, no
  BOM: byte-identical CSV).
- The stored archives and the benches are unaffected (no wrist bench uses `bench_masses`; no
  bench maps a BOM).
