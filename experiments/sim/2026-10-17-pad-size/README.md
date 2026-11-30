# Wipe pad at the folded cloth's size (2026-10-17)

Sim-engineer, dispatched 2026-10-17 12:10. Report: `docs/research/2026-10-17-pad-size.md`.
Pad sizes (`biogripper/sim/tasks.py` `PAD_FOLDS`): spike = 20 x 20 x 5 mm, 2 g (the protocol
until 2026-10-17); four = 100 x 100 x 2.8 mm, 12 g (default, decided by Francis, request thread
2026-10-17); eight = 50 x 100 x 5.6 mm, 12 g. MuJoCo 3.15, CPU, 16 processes.
Control = `ee87183ac012` (`tests/sim/data/rq85_pinch_control.json`), fixture = `a460bbd39fbb`
(`tests/fixtures/vertebral_3finger.json`).

## Protocol S1 to S4, 5 poses each (`protocol-<fold>-<design>.json`)

| Design | Pad | Pad held (of 20) | Successes | Coverage S1 / S2 | Peak S1 / S2, N | Protective stops | Score (surface) | Runtime per trial, s (mean, max) |
|---|---|---|---|---|---|---|---|---|
| control | spike | 15 | 0 | 0.40-0.87 / 0.55-0.84 | 25.8-28.4 / 17.1-21.6 | 10 | 0.222 | 7.7, 14.5 |
| control | four | 0 | 0 | 0 / 0 | 60.5-78.3 / 35.7-70.5 | 16 | 0.166 | 5.7, 15.3 |
| control | eight | 18 | 8 (S1 5/5, S2 3/5) | 0.91-1.0 / 0.99-1.0 | 17.2-18.9 / 17.1-22.4 | 10 | 0.455 | 8.6, 16.5 |
| fixture | spike | 0 | 0 | 0-0.02 / 0-0.03 | 10.3-33.4 / 9.7-296.3 | 12 | 0.102 | 9.5, 14.8 |
| fixture | four | 0 | 0 | 0 / 0 | 5.6-8.1 / 6.1-10.4 | 10 | 0.131 | 15.6, 23.2 |
| fixture | eight | 0 | 0 | 0 / 0 | 7.6-8.1 / 6.1-6.5 | 10 | 0.133 | 12.2, 18.7 |

Outcome with the default (four): neither gripper picks the pad up. The 100 mm pad is wider than
the 2F-85 jaws open (tips at 44 to 45 mm from the axis, all of the 16.3 N jaw force along the
tool axis, on the pad's top) and than the fixture's fingertip gap (no finger-pad contact at all).
The pad stays on the tray; the fixture's surface score rises (0.102 to 0.131) only through lower
peak forces without a pad, the control's falls (0.222 to 0.166).

## Full protocol, all twelve pairs (`full-<fold>-<design>.json`, `--no-cad`, 16 processes)

| Design | Pad | Wall per candidate, s | Trial CPU, s | Score |
|---|---|---|---|---|
| fixture | spike | 34.4 | 382.9 | 0.238 |
| fixture | four | 44.4 | 529.2 | 0.247 |
| control | spike | 25.5 | 286.3 | 0.198 |
| control | four | 22.4 | 247.1 | 0.179 |

## Diagnosis table, pose 0, S1 to S4 (`diagnosis-<fold>-<design>.json`, `.txt`)

`scripts/wipe_slip_diagnosis.py --fold <fold>`, same variants for every size; the finer-grid
variant for the folded pads is in `diagnosis-<fold>-<design>-grid.*` (doubled grid, 3 vertex layers).

| Design | Pad | Default: held (of 4), lost at | Finger-pad force, N | Variants holding in 3 or more of 4 pairs (of 11; fixture 12) |
|---|---|---|---|---|
| control | spike | 3, S3 in the carry | 16.9 | 9 (not: no priority, g 1.0) |
| control | four | 0, all at the lift (249 ms) | 16.4, axial share 1.00 | 0 |
| control | eight | 3, S3 in the carry | 17.3 | 10 (not: no priority; g 1.0 holds with coverage 0) |
| fixture | spike | 0, wipe +1.2 s or carry | 7.3 | 0 |
| fixture | four | 0, at the lift (240 ms) | 0 | 0 |
| fixture | eight | 0, at the lift (233 ms) | 0 (18.7 with `press_in`) | 0 |

## Media contact priority, M1 to M4, 5 poses (`media-priority-<design>.json`, `.txt`)

| Design | Pair | Priority 0: successes, peak N | Priority 1: successes, peak N |
|---|---|---|---|
| fixture | M1 | 0, 0 (no contact) | 0, 0 (no contact) |
| fixture | M2 | 1, 3.4-5.8 | 1, 5.7-46.6 (hold margin 5 N in one) |
| fixture | M3 | 0, 0 (no contact) | 0, 0 (no contact) |
| fixture | M4 | 0, 0 | 0, 0 (rigid brush, unchanged) |
| control | M1 | 2, 1.1-3.4 | 0, 22.4-60.8 |
| control | M2 | 0, 3.3-13.4 | 0, 33.3-62.9 |
| control | M3 | 0, 16.2-23.2 | 0, 15.1-18.2 |
| control | M4 | 0, 19.6-24.8 | 0, 19.6-24.8 |

## Reproduce

```
uv run biogripper sim <design.json> --tasks surface --jobs 16 --pad-fold four|eight|spike   # build/<id>/sim.json
uv run biogripper sim <design.json> --tasks all --jobs 16 --no-cad --pad-fold four|spike     # row on stdout
uv run python scripts/wipe_slip_diagnosis.py --design <design.json> --pairs S1,S2,S3,S4 --poses 1 --jobs 16 \
    --variants base,no_priority,mu_1.0,mass_8g,grid_9x9x5,g_0.25,g_1.0,tips_at_bottom,tips_top_20pc,press_in,transit_5cm_s \
    --fold four --out experiments/sim/2026-10-17-pad-size/diagnosis-four-<id>.json
uv run python scripts/media_priority_runs.py --design <design.json> --out experiments/sim/2026-10-17-pad-size/media-priority-<id>.json
```
