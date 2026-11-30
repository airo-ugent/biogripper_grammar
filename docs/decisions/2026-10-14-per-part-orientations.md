# 2026-10-14: Per-part print orientations for wrist, dxl_wrist, palm and dxl_joint

Written by the cad-engineer (Opus) for the orchestrator, closing items 1 to 4 of "Open
(cad-engineer, template changes)" in `2026-10-14-print-orientation-keys.md`. No part geometry
changed and no parameter range changed. The bricks are `wrist`, `dxl_wrist`, `palm` and
`dxl_joint`; each template gets a `part_orientations(p)` hook (read by `biogripper/compiler/cad/assemble.py`
into `PartRecord.orientation` and by the brick benches). `ORIENT_UP` gets one new key and two
comment updates. Brick YAML `printability.orientation` keys are unchanged; they stay the
brick-level fallback; only their comments now point here.

## Change

| Brick | Part | Key | Up | Condition |
|---|---|---|---|---|
| `dxl_wrist` | `housing` | `wrist_axis_vertical` | +X | both axes |
| `dxl_wrist` | `output` | `wrist_axis_reversed` | -X | both axes |
| `wrist` | `segNN` | `pin_axis_vertical` | +Y | `family: vertebra` (on its side, bend axis up) |
| `wrist` | `ring`, `plate` | `wrist_axis_vertical` | +X | unchanged |
| `palm` | (one part) | `flange_down` | +Z | `spool_count` = 0 (unchanged) |
| `palm` | (one part) | `flange_up` | -Z | `spool_count` > 0: finger side on the bed, bay drum up |
| `dxl_joint` | `housing` | `flat` | +Z | unchanged |
| `dxl_joint` | `fork` | `distal_down` (new) | -X | cross plate on the bed |
| `dxl_joint` | `crank`, `link` | `pin_axis_vertical` | +Y | `horn: offset`; flat plates on the bed |

New key `distal_down` (-X, base.py frame, distal face on the bed); `wrist_axis_reversed` has
the same vector but names the wrist frame, so the fork gets its own name, like `proximal_down`.

## Overhang fraction, before (YAML key) and after (part key)

DfM limit 0.25, 50 degrees. In-memory tessellation at 0.02 mm (script in the dispatch's
scratchpad, not kept); "compiled" rows from STL of a compile of the 3-finger fixture with a
`dxl_wrist` and finger 0 as `dxl_joint` (axial) + `dxl_joint` (offset, 45 mm).

| Brick, case | Part | Before | After |
|---|---|---|---|
| `dxl_wrist` flex xl330 (default) | housing | 0.151 | 0.051 |
| | output | 0.015 | 0.015 |
| `dxl_wrist` roll xl330 | housing | 0.229 | 0.004 |
| | output | 0.000 | 0.000 |
| `dxl_wrist` flex xm430 | housing / output | 0.105 / 0.014 | 0.065 / 0.014 |
| `dxl_wrist` roll xm430 | housing / output | 0.240 / 0.000 | 0.002 / 0.000 |
| `wrist` vertebra 2 x 10 mm (default) | seg00, seg01 | 0.138 | 0.027 |
| `wrist` vertebra 2 x 16 mm | segs | 0.132 | 0.032 |
| `wrist` vertebra 3 x 4 mm | segs | 0.000 | 0.016 |
| `wrist`, any | ring / plate | 0.009 / 0.009 | 0.009 / 0.009 |
| `palm` no bay (default) | - | 0.004 | 0.004 |
| `palm` bay, 3 fingers, D 74 | - | 0.182 | 0.066 |
| `palm` bay, 2 fingers, D 50 | - | 0.072 | 0.046 |
| `palm` bay, 3 fingers, D 90 | - | 0.238 | 0.052 |
| `palm` bay, fixture compile (compiled) | hub | 0.182 | 0.080 |
| `dxl_joint` axial xl330 35 mm (default) | housing / fork | 0.021 / 0.039 | 0.021 / 0.024 |
| `dxl_joint` offset xl330 45 mm | housing / fork | 0.031 / 0.034 | 0.031 / 0.024 |
| | crank / link | 0.083 / 0.044 | 0.000 / 0.000 |
| `dxl_joint` axial xm430 43 mm | housing / fork | 0.017 / 0.032 | 0.017 / 0.019 |
| `dxl_joint` offset xm430 55 mm | fork / crank / link | 0.028 / 0.058 / 0.037 | 0.020 / 0.000 / 0.000 |
| `dxl_joint` axial range 180, 55 mm | fork | 0.044 | 0.020 |
| `dxl_wrist` + `dxl_joint` fixture compile (compiled) | wrist_housing | 0.151 | 0.050 |
| | f0_seg00_fork / f0_seg01_fork | 0.039 / 0.035 | 0.022 / 0.023 |
| | f0_seg01_crank / link | 0.086 / 0.040 | 0.000 / 0.000 |

The vertebra wrist at 4 mm pitch is the one case where the side is worse (0.016 against
0.000); both are far under the limit, and one orientation per family keeps the slicer plate
uniform. The palm at D 90 with the bay (0.238 at +Z) was 0.012 under the limit before.

## Not changed, for the orchestrator

- `wrist` ring and plate measure 0.000 at -X against 0.009 at +X, and at -X the insert bores
  and counterbores open upward instead of onto the bed (no first-layer squish at the insert
  mouth). Left at +X, the passive wrists' convention (`DISK_ORIENT`); a one-line change in
  `WristCAD.part_orientations` if wanted. The same holds for the `dxl_wrist` housing base ring,
  but the housing as a whole is best at +X.
- Per-brick archives of these four bricks were run with the brick-level key; their DfM validity
  can change on a re-run (`bricks qd`), as noted in the orientation-keys entry.

## Tests

`tests/cad/test_templates.py`: `assert_orients_every_part` (every part named, every key
resolves through `orient_up`, the expected key per part) inside
`test_dxl_joint_builds_for_every_servo` and `test_dxl_wrist_builds_for_every_servo`.
`test_compiled_parts_carry_the_template_orientations` (the fixture hub is `flange_up`; a
compile with `dxl_wrist` and two `dxl_joint` segments carries the keys in
`PartRecord.orientation`, and the DfM critic reads them with every part under 0.1).
