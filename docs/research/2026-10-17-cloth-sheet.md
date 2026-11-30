# Wipe pad as a draping cloth sheet (2026-10-17)

Sim-engineer, dispatched 2026-10-17 14:00 after Raman's remark on the fold-in-four video (the
block is a flat-topped square, not a cloth, and no gripper lifts the 100 mm block). Data:
`experiments/sim/2026-10-17-cloth-sheet/` (below `E/`, tables in `E/README.md`). Control
`ee87183ac012` (`tests/sim/data/rq85_pinch_control.json`), fixture `a460bbd39fbb`
(`tests/fixtures/vertebral_3finger.json`). MuJoCo 3.15 on the CPU, at most 16 simulation
processes. Francis has not chosen between block and sheet; nothing here changes the default.

## The sheet model

`biogripper/sim/tasks.py`: `PAD_MODEL` "block" (default, the 3D trilinear flex, XML unchanged)
or "sheet"; a task carries its own choice (`with_pad_model`, `obj["pad_model"]`), so it reaches
the forkserver workers like `PAD_FOLD`. Tools: `biogripper sim --pad-model sheet [--pad-elem m]`,
`biogripper render protocol --pad-model sheet --pad-fold four`. `sim.json` carries `pad_model`
(`{"model", "sheet_elem_m"}`), every recording carries it in `meta`, `protocol_settings()`
carries `PAD_MODEL` and `PAD_SHEET_ELEM_M`, and the video overlay prints it.

- Geometry: one 2D flexcomp grid of the folded size (100 x 100 mm folded in four, 50 x 100 mm in
  eight), vertices every `PAD_SHEET_ELEM_M` = 10 mm, vertex radius = half the folded thickness
  (1.4 mm in four, 2.8 mm in eight). Reason for one thick sheet rather than stacked layers: the
  layers of a folded cloth move together under a pinch, and stacked sheets would need
  self-collision to stay apart and four to eight times the vertices, at a step cost that is
  already 5 times the block's with one sheet (below).
- Stiffness: the Task 5 cloth settings (`docs/decisions/2026-10-14-sim-backend.md`,
  `tasks.cloth_xml`): edges as equality constraints at the contact impedance (solref 0.002 1,
  inextensible), edge damping 0.001, no bending stiffness, no 2D elasticity, no self-collision.
  No sourced value for a folded microfibre's bending stiffness was found or used.
- Mass 12 g (`media.cloth_mass_kg`, the whole cloth), friction 0.6 (`media.pad_friction`), the
  pad's contact priority 1; nothing in `params.yaml` changed.
- Two protocol rules for the sheet only (`protocol._wipe`): the "pad held" point is the mean of
  the vertices within 8 mm of a gripper contact at the end of the close (the rule the flex media
  already use; the centroid of all vertices moves in the hand while the sheet gathers and hangs,
  so it would read a held cloth as lost), and after the lift the TCP moves to the sheet's lowest point along the
  tool axis. Without the second rule the gathered cloth hangs about 2 cm below the planned pad
  bottom, meets the tile during the 20 cm/s transit, and the protective stop ends S1 trial 0 at
  74.5 N. Block trials are unaffected.

## Mesh dependence (control, S1, fold four)

| Spacing | Pad held (of 5) | Successes | Coverage, poses 0 to 4 | s per trial |
|---|---|---|---|---|
| 10 mm (11 x 11) | 2 | 1 | 0.15, 0.81, 1.00, 0.00, 1.00 | 34 to 118 |
| 7.1 mm (15 x 15) | 2 | 2 | 0.00, 1.00, 1.00, 0.99, 0.00 | 75 to 390 |
| 5 mm (21 x 21) | 1 | 0 | 0.00, 0.79, 0.00, 0.81, 0.00 | 250 to 1,022 |

S1 trial 0: at 10 mm the jaws lift the gathered cloth and lose it 4 s into the raster (coverage
0.15, peak 14.8 N, 44 s run alone); at 5 mm they gather it to 55 x 59 mm and drop it in the
lift (coverage 0, 22.1 N, 572 s alone). No spacing matches the next finer one, per trial or in
the totals, so there is no coarsest converged spacing to pick. With the predecessor's 14, 20 and
25 mm runs (`docs/research/2026-10-17-pad-size.md`), the pick outcome depends on the grid at
every spacing tried. 10 mm stays the default spacing for the comparison below because finer
grids cost 3 to 7 times as much (S1 mean per trial 86, 251 and 565 s at 10, 7.1 and 5 mm); the sheet results are therefore not mesh-converged.

## Results, S1 and S2, five poses (`E/README.md`)

| Design | Fold | Model | Pad held | Successes | Coverage S1 / S2 | Peak S1 / S2, N | s per trial, mean (max) |
|---|---|---|---|---|---|---|---|
| control | four | block | 0/10 | 0 | 0 / 0 | 60.5-78.3 / 35.7-70.5 | 7.6 (15.3) |
| control | four | sheet | 4/10 | 3 | 0.00-1.00 / 0.00-0.97 | 12.1-19.4 / 10.7-21.6 | 81.3 (117.6) |
| control | eight | block | 10/10 | 8 | 0.91-1.00 / 0.99-1.00 | 17.2-18.9 / 17.1-22.4 | 14.4 (16.5) |
| control | eight | sheet | 10/10 | 3 | 0.00-0.98 / 0.00-0.99 | 14.5-26.3 / 13.6-27.3 | 42.9 (52.0) |
| fixture | four | block | 0/10 | 0 | 0 / 0 | 5.6-8.1 / 6.1-10.4 | 21.6 (23.2) |
| fixture | four | sheet | 0/10 | 0 | 0 / 0 | 8.6-9.7 / 8.5-10.8 | 72.4 (77.5) |
| fixture | eight | block | 0/10 | 0 | 0 / 0 | 7.6-8.1 / 6.1-6.5 | 17.9 (18.7) |
| fixture | eight | sheet | 0/10 | 0 | 0 / 0 | 8.6-9.7 / 8.5-10.6 | 21.7 (23.2) |

- Folded in four, the 2F-85 jaws (tips 44 to 45 mm from the axis) close on the cloth's top, drag
  it inward and lift a gathered wad in 4 of 10 trials; the block was never lifted (0 of 10).
  Three of the four held trials succeed (coverage 0.95 to 1.00, peaks 10.7 to 15.8 N).
- Folded in eight, the sheet is held in 10 of 10 like the block, but 3 successes against 8: the
  hanging cloth raises peaks to 26.3 and 27.3 N (over the 20 N limit) and gives coverage 0.81 to
  0.89 in three trials; pose 0 is held with coverage 0 on both pairs.
- The fixture never touches the sheet in either fold (finger force 0 N): under the straddle rule
  its tips stay over the cloth's top and rise while closing; with `PAD_DEPTH_RULE` "press"
  (S1 trial 0) still 0 N. Its surface score with the sheet is that of a bare-finger wipe.

## Runtime

Step cost at rest on the tray (`E/step-cost.txt`): block 0.36 ms, sheet 1.92 ms at 10 mm,
15.1 ms at 5 mm (Newton); the 320 (10 mm) or 1,240 (5 mm) edge equality rows dominate. The CG
solver halves the 10 mm cost (0.94 ms); a solver change is a Task 5 setting and its effect on
outcomes is not measured, so it is not adopted. The sheet costs for the whole trial, also while it
lies untouched on the tray (the fixture's sheet trials take 72 s against 22 s with the block).

Full protocol per candidate (60 trials; S3 and S4 sheet trials assumed to cost like S1 and S2,
not run): control 1,759 s trial CPU, 118 s wall on 16 or 24 processes (the longest trial bounds
it); fixture 1,664 s CPU, 104 s on 16, 78 s on 24. The block: 22.4 and 44.4 s on 16 processes.

- Design rounds, 10 rounds x 10 candidates = 100 candidates: 2.9 to 3.3 h on 16 processes with
  the sheet against 0.6 to 1.2 h with the block; the blind and MAP-Elites arms add the same each;
  the 2,000-evaluation library run would take 58 to 66 h against 12 to 25 h.
- Shortlist only (6 designs): 10 to 12 min on 16 processes, 8 to 12 min on 24.
- At 5 mm the S1 sheet trials take 565 s on average (6.6 times the 10 mm mean of 86 s): about 12 min of
  trial CPU per process and 17 min wall per candidate on 16 processes (longest trial 1,022 s),
  usable for the shortlist only.

## Renders

`scratchpad/render/protocol_ee87183ac012_S1_sheet4.mp4` (1280 x 720, 2x) with `.json`, `.npz`,
`_mid.jpg` (17.6 s, mid-raster), `_carry.jpg`, `_held.jpg` and the close-ups
`_closeup_{close,carry,held,mid}.jpg`. The renderer (`biogripper/viz/geoms.py`) now draws a 2D
flex as its triangles after two Loop subdivision steps (corners kept), thickened by the vertex
radius on both sides and closed along the edge; before, it drew the bare mid-surface triangles.
The overlay reads "pad model: sheet (cloth as a 2D flex sheet, 100 x 100 x 2.8 mm)". Checked by
eye on the mid frame and the close-ups: in the close-ups the cloth shows ripples at the close, a
hanging gathered wad in the carry and a crumpled heap on the tile after it is lost.

What still looks wrong:
1. In the protocol camera (the whole tray, patch and carry height) the cloth is about 40 px wide;
   its folds are legible only in the close-ups.
2. Without bending stiffness the 100 mm cloth collapses into a rope-like wad 30 x 40 mm under the
   jaws; four layers of microfibre would stay in broader folds.
3. Without self-collision the wad passes through itself; in the close-ups the layers merge into
   one blob.
4. During the wipe the cloth sits under the jaw tips and the tips also touch the tile (12.4 N
   contact force at 7.0 s with 21.2 N grip), so it is not a flat cloth face under the hand.
5. At the start the cloth is still a perfect flat square on the tray (the folded state), with no
   pre-existing wrinkles.

## Open

1. The sheet's pick outcome is not mesh-converged (10, 7.1 and 5 mm disagree). A converged cloth
   pick probably needs bending stiffness or self-collision; both raise the cost further.
2. A sourced bending stiffness for folded microfibre (or a measurement in the wiping coupon,
   Task 18) is missing; the sheet uses the spike's inextensible, bending-free cloth.
3. The two sheet-only protocol rules (held vertices, TCP re-measured after the lift) are
   proposals for `prereg-v1` if the sheet is chosen, through the experiment-registrar.
4. Block or sheet, and the fold, are Francis's decisions.

## Reproduce

Commands in `E/README.md`. Tests: `tests/sim/test_tasks.py::test_pad_model_sheet`,
`tests/viz/test_viz.py::test_sheet_subdivision_and_shell`,
`tests/viz/test_protocol_render.py::test_pad_model_in_settings_meta_and_overlay`.
