# Media and instrument models (2026-10-20)

Sim-engineer, dispatched 2026-10-20 03:30 (night, CPU only, at most 12 processes). Report:
`docs/research/2026-10-20-media-models.md`. Designs: fixture `a460bbd39fbb`
(`tests/fixtures/vertebral_3finger.json`, g* 0.5469 under both placements) and control
`ee87183ac012` (`tests/sim/data/rq85_pinch_control.json`, g* 0.1406, 0.1875 under `deep_gap`);
`calib.json`. Poses 0 to 4 of each pair. MuJoCo 3.15, Newton, 1 ms. Protocol defaults unchanged;
every option travels with the task (`tasks.with_media_options`, `tasks.with_media_geometry`).

## Files

One JSON line per trial (`scripts/media_models.py run --set <name>`): the protocol's
`TrialResult` fields (`success`, `retained`, `peak_force_n`, `medium_support`, `hold_margin_n`,
`wall_s`, `reason`), the variant (`variant`, `set_v`), `design`, `pair`, `pose`, `g_star`,
`wall_total_s`, and `diag`, read off the state after every step by a read-only recorder:
per phase (`diag.phases.<phase>`) the largest 5 ms-filtered normal force of the gripper on the
object (`peak_grip_obj_n`), of the gripper on the table and supports (`peak_grip_env_n`), of the
object on the table and supports (`peak_obj_env_n`), and at the phase end the weight share
(`support`), the gripper-object contact count (`ncon`) and the tracked point's drift in the hand
(`drift_mm`); at the end of `arrive` and `close` the fingertip sites (`tips`: radial distance from
the object centre, height over the table, clearance to the object's side, per-finger normal force)
and the lowest gripper point; `rest_tip_r_mm` the tip sites' distance from the gap centre at rest.

| File | Variants | Trials |
|---|---|---|
| `cloth.jsonl` | M1, M2: `prio0` (averaged contact), `prio1` (protocol), `prio1-rules` and `prio0-rules` (mass held rule and pressure threshold) | 80 |
| `cloth_split.jsonl` | M1, M2, priority 1: `prio1-pressure` (vertex rule, pressure threshold), `prio1-mass` (mass rule, contact threshold) | 40 |
| `cloth_press.jsonl` | M1, M2: the pad's press grasp (`media_grasp` press) with priority 1, with the rules, priority 0 with the rules, and the twin cloth with the rules | 80 |
| `sponge.jsonl` | M3 collision grids 6 x 5 x 3 (protocol), 11 x 8 x 4, 21 x 15 x 7 | 30 |
| `sponge_dof.jsonl` | M3 quadratic dof at 6 x 5 x 3 and 11 x 8 x 4 | 20 |
| `sponge_rules.jsonl` | M3 with the mass rule and pressure threshold at 6 x 5 x 3 and 11 x 8 x 4 | 20 |
| `sponge_rot.jsonl` | M3 turned 90 degrees (70 mm along x), grids 5 x 6 x 3, 8 x 11 x 4, 15 x 21 x 7 | 30 |
| `sponge_rot_rules.jsonl` | the same with the mass rule and pressure threshold, 5 x 6 x 3 and 8 x 11 x 4 | 20 |
| `instr.jsonl` | I1 to I4, placement `default` and `deep_gap` | 80 |
| `instr_blade.jsonl` | I4 with the fingertips 10 and 20 mm below the blade top (`placement` {"engage_m": ...}, diagnosis) | 20 |
| `twin.jsonl` | M1, M2, M4 under `MEDIA_GEOMETRY` "twin"; M1, M2 twin with the rules; M4 placeholder | 60 |
| `media-table.json` | size, mass, contact parameters and grid of I1 to I4, M1 to M4 as built, placeholder and twin (`scripts/media_table.py`) | - |
| `gap.json` | opening of both designs at rest per depth band (`scripts/media_models.py gap`) | - |
| `calib.json` | g* per design and placement | - |

## Reproduce

```
uv run python scripts/media_table.py
uv run python scripts/media_models.py calib
uv run python scripts/media_models.py run --set <name> --jobs 12
uv run python scripts/media_models.py table
uv run python scripts/media_models.py converge <variant a> <variant b>
uv run python scripts/media_models.py gap
uv run python scripts/media_models_phases.py <set> <variant>[,<variant>] <design> <pair>
```
Wall seconds per trial were measured with 12 trials running at once on the 64-core machine.
