# Sheet pad convergence (2026-10-20)

Sim-engineer, dispatched 2026-10-20 01:37 (night, CPU only, at most 12 processes). Report:
`docs/research/2026-10-20-sheet-convergence.md`. Control `ee87183ac012`
(`tests/sim/data/rq85_pinch_control.json`, g* 0.1406), pairs S1 and S2, poses 0 to 4, the sheet
pad (`tasks.PAD_MODEL` "sheet") folded in eight (50 x 100 x 5.6 mm) or four (100 x 100 x 2.8 mm),
12 g. MuJoCo 3.15.0, Newton, 1 ms unless the variant says otherwise. Defaults of the protocol
are unchanged; every option is carried by the task (`tasks.with_sheet_options`).

## Files

One JSON line per trial, appended as trials finish (`scripts/sheet_convergence.py run --set <name>`):
the protocol's `TrialResult` fields (`success`, `coverage`, `retained`, `peak_force_n`, `wall_s`,
`pad_support`, `reason`), the variant (`variant`, `v`), and `diag`, read off the state after every
step by a read-only recorder (results with and without it are identical: compare
`cost.jsonl` "-nodiag" rows with `mesh8.jsonl`).

| File | Variants | Trials |
|---|---|---|
| `mesh8.jsonl` | fold eight, 12.5, 10, 8.3, 7.1 mm | 40 |
| `mesh8_rep.jsonl` | the same again with the peak split and the cloth's extent in hand (bit-identical results) | 40 |
| `mesh8_fine.jsonl` | fold eight, 6.25 mm (5 mm is below the 5.6 mm vertex diameter) | 10 |
| `mesh4.jsonl`, `mesh4_fine.jsonl`, `mesh4_5.jsonl`, `wad4.jsonl` | fold four, 10 and 8.3 mm; 7.1 mm; 6.25 and 5 mm; 10 mm repeat (S1) | 20, 10, 20, 5 |
| `solver8.jsonl`, `solver8_more.jsonl` | fold eight, CG at 10 and 7.1 mm; Newton with 2 substeps (0.5 ms) at 12.5, 10, 8.3, 7.1 mm | 40, 20 |
| `bend8.jsonl`, `bend8_more.jsonl`, `bend8_dt.jsonl`, `bend4.jsonl` | bending D = 1e-4, 1e-3, 1e-2 N m (fold eight, 10 and 7.1 mm), D = 1e-4 at 12.5, 8.3 mm and with 2 substeps at 10 mm, fold four D = 1e-4, 1e-3 at 10 mm | 60, 20, 10, 20 |
| `press.jsonl` | press-then-pick, S1, fold four 10 mm (depth 1.4, 2.8 mm), fold eight 10 mm (2.8, 5.6 mm) | 20 |
| `cost.jsonl` | S1 without the recorder: fold eight 12.5 to 6.25 mm, D = 1e-3 at 10 and 7.1 mm, the block folded in eight | 40 |
| `bend-cal.json` | MuJoCo flex bending against the grid spacing (cantilever, `bend-cal`) | 7 rows |

The five block rows of `cost.jsonl` were re-run after `protocol.flex_mass` replaced a vertex-body
sum that counted the trilinear block's node masses 16.5 times (its `pad_support` read 0.061, now
1.00); no other row is affected (a sheet's vertices are its bodies).

`diag` keys: `n_held` and `held_share` (vertices within 8 mm of a gripper contact at the end of
the close, the protocol's held set), `lost_phase` and `max_drift_mm` (that set's mean leaving
2 cm in the flange frame), `phases.<name>.support` (share of the cloth's weight carried by the
gripper, full contact force with friction, at the end of the phase), `phases.<name>.extent_mm`
(cloth extent in the flange frame at the end of lift and carry), `coverage_alt` (raster coverage
with the per-contact threshold 0.05 N, 0.05 N x vertex area / 1 cm2, and > 0 N),
`peak_grip_env_n` and `peak_pad_env_n` (5 ms-filtered gripper-on-fixture/table and
cloth-on-fixture/table force from the descent on), `raster_ncon` and `raster_fn_median`
(cloth-on-tile contacts and their median force every 0.5 s of raster), `niter_max`, `warnings`.

## Tables

```
uv run python scripts/sheet_convergence.py summary    # per variant, and the perturbation pairs
uv run python scripts/sheet_convergence.py converge   # successive spacings per family
uv run python scripts/sheet_convergence.py bend-cal   # writes bend-cal.json
```

Rules in the tables: "protocol" = the current rules (held vertices within 2 cm, 0.05 N per
contact); "mass" = held when the gripper carries at least half the cloth's weight in the last
0.2 s of the final raise (`pad_support` >= 0.5, `protocol.PAD_HELD_RULE` "mass"); "mass+pressure"
= the mass rule with coverage from the pressure threshold. Success = coverage >= 0.9, peak < 20 N
and held.
