# Wipe pad as a cloth sheet (2026-10-17)

Sim-engineer, dispatched 2026-10-17 14:00. Report: `docs/research/2026-10-17-cloth-sheet.md`.
`tasks.PAD_MODEL`: "block" (3D trilinear flex, default, unchanged) or "sheet" (the folded cloth
as one 2D flex grid, the folded thickness as vertex radius, inextensible edges at the contact
impedance as in the Task 5 cloth, no bending stiffness, no self-collision, 12 g, friction 0.6,
vertices every `PAD_SHEET_ELEM_M` = 10 mm). MuJoCo 3.15, CPU, at most 16 simulation processes.
Control = `ee87183ac012` (`tests/sim/data/rq85_pinch_control.json`), fixture = `a460bbd39fbb`
(`tests/fixtures/vertebral_3finger.json`). Pairs S1 and S2, five poses each. S1/S2 force
limit 20 N.

## Sheet against block, S1 and S2 (`protocol-sheet-<fold>-<design>.json`)

Block rows: `experiments/sim/2026-10-17-pad-size/protocol-<fold>-<design>.json` (S1 and S2 only).

| Design | Pad model | Fold | Pad held S1 / S2 | Successes S1 / S2 | Coverage S1 / S2 | Peak S1 / S2, N | s per trial, mean (max) |
|---|---|---|---|---|---|---|---|
| control | block | four | 0/5 / 0/5 | 0 / 0 | 0 / 0 | 60.5-78.3 / 35.7-70.5 | 7.6 (15.3) |
| control | sheet | four | 2/5 / 2/5 | 1 / 2 | 0.00-1.00 / 0.00-0.97 | 12.1-19.4 / 10.7-21.6 | 81.3 (117.6) |
| control | block | eight | 5/5 / 5/5 | 5 / 3 | 0.91-1.00 / 0.99-1.00 | 17.2-18.9 / 17.1-22.4 | 14.4 (16.5) |
| control | sheet | eight | 5/5 / 5/5 | 1 / 2 | 0.00-0.98 / 0.00-0.99 | 14.5-26.3 / 13.6-27.3 | 42.9 (52.0) |
| fixture | block | four | 0/5 / 0/5 | 0 / 0 | 0 / 0 | 5.6-8.1 / 6.1-10.4 | 21.6 (23.2) |
| fixture | sheet | four | 0/5 / 0/5 | 0 / 0 | 0 / 0 | 8.6-9.7 / 8.5-10.8 | 72.4 (77.5) |
| fixture | block | eight | 0/5 / 0/5 | 0 / 0 | 0 / 0 | 7.6-8.1 / 6.1-6.5 | 17.9 (18.7) |
| fixture | sheet | eight | 0/5 / 0/5 | 0 / 0 | 0 / 0 | 8.6-9.7 / 8.5-10.6 | 21.7 (23.2) |

Per trial, control, sheet, fold four (coverage; held; peak N): S1 0.15 n 14.8, 0.81 y 12.1,
1.00 y 15.8 (success), 0.00 n 19.4, 1.00 n 13.5; S2 0.93 n 21.6, 0.09 n 12.4, 0.97 y 10.7
(success), 0.00 n 12.4, 0.95 y 12.7 (success). The fixture never touches the sheet: its
fingertips stay over the cloth's top under the straddle depth rule and rise while closing; with
`PAD_DEPTH_RULE` "press" (S1 trial 0, `fixture-s1-trial0-straddle-press.jsonl`) the finger force
on the cloth is still 0 N.

## Mesh dependence, control, S1, fold four

| Spacing | Grid | Pad held (of 5) | Successes | Coverage per pose 0 to 4 | Peak, N | s per trial, min to max | S1 trial 0 |
|---|---|---|---|---|---|---|---|
| 10 mm | 11 x 11 | 2 | 1 | 0.15, 0.81, 1.00, 0.00, 1.00 | 12.1-19.4 | 34-118 | lifted, lost 4 s into the raster; coverage 0.15, 14.8 N, 44 s (alone) |
| 7.1 mm | 15 x 15 | 2 | 2 | 0.00, 1.00, 1.00, 0.99, 0.00 | 12.2-27.2 | 75-390 | not wiped (raster not completed), 22.1 N |
| 5 mm | 21 x 21 | 1 | 0 | 0.00, 0.79, 0.00, 0.81, 0.00 | 12.0-27.2 | 250-1,022 | gathered, dropped in the lift (grip 0 N at 2.2 s), coverage 0, 22.1 N, 572 s (alone) |

Files: `protocol-sheet-four-ee87183ac012.json` (10 mm), `mesh-s1-7mm-ee87183ac012.json`,
`mesh-s1-5mm-ee87183ac012.json`, `mesh-s1-trial0-ee87183ac012.jsonl` (10 and 5 mm, trial 0 run
alone). No spacing reproduces the next finer one: trial 0 is lifted at 10 mm and dropped at
5 mm, and per pose the outcomes disagree at every pair of spacings. 10 mm stays the default only
because it is the coarsest spacing the folded thickness allows within budget; it is not
mesh-converged. MuJoCo needs the spacing above the vertex diameter (2.8 mm folded in four,
5.6 mm in eight).

## Step cost (`step-cost.txt`)

At rest on the tray: block 0.36 ms per step, sheet 10 mm 1.92 ms (Newton, the protocol's
solver; 0.94 ms with CG, 1.36 ms with PGS, not adopted), sheet 5 mm 15.1 ms. The sheet's
inextensible edges add one equality row each: 320 at 10 mm, 1,240 at 5 mm (constraint rows 479
and 1,399 against 159 for the block).

## Runtime per candidate, full protocol (60 trials), sheet fold four at 10 mm

Estimate: trial CPU = the 40 instrument and media trials as measured in
`experiments/sim/2026-10-17-pad-size/full-four-<design>.json` (control 133 s, fixture 217 s)
plus 20 surface trials at the S1/S2 sheet mean (control 81.3 s, fixture 72.4 s; S3 and S4 not
run with the sheet, assumed equal). Wall = max(trial CPU / processes, longest trial).

| Design | Trial CPU, s | 16 processes, s | 24 processes, s | Block, 16 processes (measured), s |
|---|---|---|---|---|
| control | 1,759 | 118 (longest trial) | 118 (longest trial) | 22.4 |
| fixture | 1,664 | 104 | 78 (longest trial) | 44.4 |

## Video

`scratchpad/render/protocol_ee87183ac012_S1_sheet4.mp4` (1280 x 720, 2x, 14.9 s video, 29.7 s
simulated) with `.json`, `.npz`, `_first.jpg`, `_carry.jpg` (2.6 s), `_held.jpg` (7.0 s),
`_mid.jpg` (17.6 s, mid-raster; the cloth was lost at about 10 s and lies on the tile) and
close-ups `_closeup_{close,carry,held,mid}.jpg` at 1.0, 2.6, 7.0 and 17.6 s (same recording,
camera fitted 6 cm around the cloth by a scratch script). No fixture video: the fixture does not
touch the sheet.

## Reproduce

```
uv run biogripper sim <design.json> --tasks S1,S2 --jobs 7 --no-slice --pad-model sheet --pad-fold four|eight [--pad-elem 0.005]
uv run --extra render biogripper render protocol tests/sim/data/rq85_pinch_control.json --pair S1 --trial 0 \
    --pad-model sheet --pad-fold four --speed 2 --out scratchpad/render/protocol_ee87183ac012_S1_sheet4.mp4
```
