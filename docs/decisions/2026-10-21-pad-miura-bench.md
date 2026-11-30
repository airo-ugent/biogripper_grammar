# 2026-10-21: pad_miura in the MJCF and on the tips bench, with the pick and wipe-hold runs

The sim-engineer (Opus) decided this on the orchestrator's dispatch of 2026-10-21 for the batch-4
follow-ups of plan Task 14b. It answers "Follow-ups per promoted brick, pad_miura" in
`docs/decisions/2026-10-21-promotions-batch-04.md`. CPU only, no Qwen, no GPU. The entry sits
under `experiments/bricks/bench.yaml` version 5, because version 6 is reserved for the Francis
decisions pass. No earlier family changes: 76 of 76 fixed points are identical to main at
2547884 (see the bistable and bristle entries of the same date). Francis can change any of this.
The numbers freeze with bench.yaml at `prereg-v1`.

## 1. MJCF (`compiler/mjcf/miura.py`, `build_mjcf`)

- Box (the default, `MIURA_MODEL = "box"`). The tip is one box, as every other tip in
  `build_mjcf`. Its length is `length_mm` (stub default 36) along the finger and its section is
  the last segment's. The stub has no section parameter. The face (`hinge_t_mm` + `panel_t_mm` +
  `relief_mm`, 3.4 mm at the defaults) sits inside the box. The box density is the panel
  material's.
- Friction. `pad_friction.pad_miura` is 0.6 with `source: default` in params.yaml. This is
  pad_plain's value. Alebooyeh 2026 (the source card) reports no grip force and no friction
  coefficient. The contact face is PLA or PETG panels, whose `segment_friction` default is 0.4,
  so the value stands only until pick coupon (a) fits it. Before this entry the key was absent,
  and `CalibParams.pad_friction` would have returned its 0.8 code fallback.
- Panels (`build_mjcf(..., miura_model="panels")`, off). Body `f{i}_tip` is the TPU backing,
  H - `panel_t_mm` thick. The panel row nearest the middle is a geom on it. Every other row is a
  child body `f{i}_tip_row{k}` on hinge `f{i}_tip_crease{k}`: axis across the finger, on the
  crease at the backing face. The rows chain outward from the anchor, so the tree has no closed
  loop. Panels use the brick material, and the finger's self-contact excludes cover the rows.
  With fewer than two rows the tip is the box.
- Hinge stiffness per crease: k = factor x E W t^3 / (12 l). This is the exposed TPU strip as a
  beam, `hinge_mm` long (l), `hinge_t_mm` thick (t) and the face width wide (W). E is TPU 95A from
  params.yaml (26 MPa, `source: default`), and the factor is the new params.yaml
  `pad_miura_hinge_law.factor` (1.0, `source: default`). At the defaults on the 16 mm bench width,
  k is 6.24 N mm/rad. The crease is taken straight across the face. A zigzag crease is longer by
  1 / sin of its angle, and the fitted factor absorbs that.
- Stops (`fold_stops`, `hinge_range`). From flat (printed flat), a row turns up to 60 deg away
  from the backing, so the face curls around a convex object. It does not turn into the backing,
  because the backing stops it. The template's `stop_concave_deg` and `stop_convex_deg` replace
  these values once `PadMiuraCAD.geometry` gives them.
- Row layout: `PadMiuraCAD.geometry(p)["rows"]` when the template provides it (`rows_source`
  metric). Otherwise a stand-in rule: rows `panel_mm` long with `hinge_mm` gaps, as many as fit,
  laid from the distal end so the face reaches the tip end and the left-over length is at the
  pin2 mount. `acute_deg` does not enter the stand-in. At the defaults this gives 2 rows,
  (-7.2, 4.8) and (6.0, 18.0) mm.

  A first layout centred the rows. It left 5.4 mm of the distal end without a face, and with it
  the panels model failed every crumpled-cloth pick (0.001). The distal layout gives the box's
  0.75.

## 2. Tips bench (`sim/bench.py`)

- Plane and textured runs as for every tip. In the box model the face is 2 mm cells over
  `length_mm` x 16 mm (18 x 8 at the defaults), flat, with `pad_friction.pad_miura`. The relief
  is not modelled. d1 is the patch area, d2 the textured ratio, and the fitness the group rule
  (0.7 cells + 0.3 (1 - cost)), as for the other tips. `body_mass: box`.
- `tips.miura.model: panels` (off) puts the cells on the panel rows of section 1 (bodies `mr{k}`,
  hinges `mr{k}_j`). Cells over a hinge gap are dropped, because the sheet there sits
  `panel_t_mm` behind the panel faces.
- Cost. The stub has `cad: null`, so the quick DfM cannot run and `cad_part` uses stand-in volumes
  (`bench.STANDIN_FAMILIES`, `_standin_pieces`):
  - a TPU body under the face (the pin2 block, holes ignored);
  - the TPU hinge sheet, L x W x `hinge_t_mm`;
  - the panel rows, `panel_t_mm` plus half the relief, in the panel material.

  The heaviest corner is 8.29 g and the defaults are 3.80 g. The stand-in also applies the
  decision's row rule ahead of the template: fewer than two rows is invalid (`rows:` reason). The
  template's own CAD and check replace all of this once the YAML names it.

## 3. Media runs (`sim/bench_media.py`, bench.yaml `tips.pick`, `tips.wipe_hold`)

The tips bench had no cloth pick and no wipe hold before this entry. Only tip_nail_scoop had a
media run, the scoop. Both runs are new. They use the protocol's media models and parameters from
`sim/tasks.py` and params.yaml `media`, and they run without the arm, as every brick bench does.
Gravity is on. pad_miura is the only family listed.

- Pick (coupon (a)). Two copies of the tip sit on a parallel jaw. Each is closed by a constant
  10 N (protocol `F_TARGET_N`), with its distal end at `TIP_GAP` over the table (1 mm for cloth,
  3 mm for the sponge). The jaw descends 20 mm, closes over 0.4 s, lifts 60 mm and holds 0.3 s.
  The score is the share of the medium's weight carried over the last 0.15 s, 1 - (table normal
  force) / (m g), in [0, 1]. The medium counts as held at 0.5 (`PAD_HELD_MASS_FRAC`). In the
  media runs the pad body collides too, behind the cells, so its end and sides meet the medium.
  The media:
  - Flat cloth: a 60 mm square of the M1 cloth, as a 2D flex with inextensible edges, the cloth's
    areal mass (300 g/m2), vertex radius 1 mm, friction 0.6 and contact priority 1. Vertices are
    every 6 mm, so the tip spans several. The task cloth's 20 mm grid is wider than the 16 mm tip.
  - Crumpled cloth: the same square laid in folds across the jaw. Every edge is at its rest
    length, and the tangent turns 60 deg x sin(2 pi (s / 30 mm + phase)). The share is averaged
    over the four phases 0, 0.25, 0.5 and 0.75. The M2 settled drop needs the task grid.
  - Sponge: the M3 flex box (10 x 7 x 3 cm, E 50 kPa, friction 0.8), with its 70 mm side between
    the jaws.
- Wipe hold (coupon (b)). The tip, face down, is pressed at 5 N (protocol `WIPE_F`) on the folded
  wiping cloth (`tasks.pad_xml`: `PAD_FOLD` eight, 50 x 100 x 5.6 mm, 12 g, `PAD_MODEL` block,
  priority 1). It is then dragged 30 mm at 50 mm/s (`RASTER_SPEED`). The two surfaces:
  - The 63 mm pipe. Its axis runs across the tip, so the length bridges the curvature, and the
    drag runs along the axis.
  - The 24 cm bowl: tangent box tiles of its 180 mm sphere every 7.5 mm, with the drag along the
    tip. The cloth starts with its corners clear of the wall.

  The score is the cloth's mean travel along the drag over the tip's, in [0, 1]. The pad is welded
  to the press slide, because the host jaw is rigid.
- The media keep their contact priority. The medium's own friction (0.6) governs its contacts
  with the tip and with the table or fixture, so `pad_friction` does not enter these runs. Tips
  differ here only through geometry and compliance. Families with leaf, spine or core cells raise
  `ValueError`.
- The runs are metrics: `pick`, `hold` and the per-medium and per-surface numbers. The fitness
  with them, 0.35 cells + 0.175 pick + 0.175 hold + 0.3 (1 - cost), splits the 0.7 as
  tip_nail_scoop's cells and scoop do. It is `tips.options.media_fitness` and is off, for the
  reasons in section 4.

## 4. Smoke run

### Three points

The stub's defaults and two corners. Low: 20 mm, panel 8, 35 deg, t 1.6, hinge 0.8 x 0.4,
relief 0, pla. High: 50 mm, panel 18, 55 deg, t 3.0, hinge 1.6 x 1.0, relief 1.2, petg. Six
evaluations ran in parallel; one serial evaluation takes 19.5 s, 0.4 s of it without the media
runs. "Fitness" is the bench as committed (group rule). "Media on" is with
`options.media_fitness`.

| Point | Model | Fitness | Media on | d1 (mm^2) | d2 | Cells | Pick | Hold | Cost | s |
|---|---|---|---|---|---|---|---|---|---|---|
| defaults | box | 0.8151 | 0.6507 | 188.4 | 0.638 | 0.932 | 0.584 | 0.341 | 0.458 | 24.2 |
| defaults | panels | 0.6822 | 0.5853 | 144.1 | 0.663 | 0.742 | 0.585 | 0.346 | 0.458 | 26.9 |
| low corner | box | 0.7722 | 0.6657 | 133.4 | 0.673 | 0.794 | 0.584 | 0.395 | 0.278 | 24.5 |
| low corner | panels | 0.8617 | 0.7067 | 105.9 | 0.710 | 0.921 | 0.584 | 0.373 | 0.278 | 24.1 |
| high corner | box | 0.7201 | 0.5729 | 196.0 | 0.628 | 0.882 | 0.583 | 0.339 | 0.658 | 25.2 |
| high corner | panels | 0.5290 | 0.4712 | 169.4 | 0.633 | 0.609 | 0.583 | 0.305 | 0.658 | 26.6 |

Per medium, at every one of the six: flat cloth 0.000 to 0.004, crumpled cloth 0.750 to 0.752,
and sponge 1.000. On the crumpled cloth, phase 0 gave 0.000 to 0.006 and phases 0.25, 0.5 and
0.75 gave 1.000 each. Pipe 0.060 to 0.080, bowl 0.547 to 0.712. The cost is 3.80 g at the
defaults, 2.30 g low and 5.45 g high, against the 8.29 g normaliser.

### The coupon's references on the same media runs (families overridden for the comparison)

| Tip | Flat cloth | Crumpled cloth | Sponge | Pick | Pipe | Bowl | Hold |
|---|---|---|---|---|---|---|---|
| pad_plain, defaults (18 mm) | 0.001 | 0.750 | 1.000 | 0.584 | 0.072 | 0.657 | 0.364 |
| pad_plain, 36 mm | 0.000 | 0.750 | 1.000 | 0.583 | 0.060 | 0.631 | 0.346 |
| pad_tread, defaults (20 mm) | 0.000 | 0.750 | 1.000 | 0.583 | 0.071 | 0.756 | 0.413 |
| pad_tread, 36 mm | 0.000 | 0.250 | 1.000 | 0.417 | 0.065 | 0.672 | 0.368 |
| pad_miura, defaults, box | 0.000 | 0.752 | 1.000 | 0.584 | 0.060 | 0.623 | 0.341 |
| pad_miura, defaults, panels | 0.004 | 0.750 | 1.000 | 0.585 | 0.064 | 0.628 | 0.346 |

### MAP-Elites, 300 evaluations (seed 6001, 16 processes, box model; not the 2,000 archive)

| Run (folder under `experiments/bricks/_candidates/`) | Invalid | Elites | Coverage | QD | Fitness min / median / max | d1 (mm^2) | d2 | s per evaluation (one process) | Wall s |
|---|---|---|---|---|---|---|---|---|---|
| as committed (`pad_miura-smoke-300`) | 52 | 4 | 0.062 | 3.273 | 0.720 / 0.790 / 0.835 | 125.8 to 220.0 | 0.611 to 0.700 | 19.7 median, 23.1 p90 | 409.9 |
| media_fitness on (`pad_miura-smoke-300-media`) | 57 | 4 | 0.062 | 2.701 | 0.539 / 0.641 / 0.684 | 122.7 to 220.0 | 0.611 to 0.700 | 21.4 median, 25.3 p90 | 433.8 |
| media on, crumpled cloth at phase 0 only (`pad_miura-smoke-300-media-phase0`) | 59 | 4 | 0.062 | 2.611 | 0.523 / 0.599 / 0.677 | 125.9 to 220.0 | 0.611 to 0.700 | 10.1 median, 11.8 p90 | 205.8 |

- Every invalid point is the row rule: fewer than two panel rows in `length_mm`.
- Every elite sits in d2 bin 1 (0.6 to 0.8), and d1 bins 3 to 6 are filled. A flat face on the
  ridge grid gives the ratio of every flat pad.
- The best elite as committed is (5, 1), fitness 0.835: 32.8 mm, panel 11.0, 55 deg, panel t
  2.49, hinge 1.00 x 0.46, relief 0.97, petg. Its cells term is 0.938, cost 0.407, pick 0.583 and
  hold 0.370.
- With the media terms on, the elite at (6, 1) is a phase-0 flip: crumpled 1.0, pick 0.667.

### What the numbers say

- Flat cloth: no rigid tip lifts it, in box or panels (weight share at most 0.005). The tip ends
  sit 1 mm over the table under the 2 mm cloth, so the closing faces slide over the cloth or
  press it flat under the tip ends. The cloth has no bending stiffness, so no fold rises between
  them. This matches the protocol's M1 trial with the control pinch (pad_plain on the 2F-85,
  medium support 0.0 on 2026-10-21). The result holds with the tip gap at 3 mm or 0 mm (shares
  0.001).
- Crumpled cloth: the fold layout decides the result, not the tip. Over eight phases at six
  lengths of pad_miura and three of pad_plain, phases 0.25, 0.5 and 0.75 gave 1.0 and phases
  0.125, 0.375, 0.625 and 0.875 gave 0.0. Only phase 0 depends on the tip: 1.0 at 28 and 48 mm
  (pad_miura) and 26 mm (pad_plain), 0.0 at the other lengths. On a single phase (the first
  smoke run, `_candidates/pad_miura-smoke-300-media-phase0/`, media weights on) the two best
  elites were such 0-to-1 flips (crumpled share 1.0 at 33.3 and 32.1 mm, fitness 0.677 against
  0.640 for the next). The four-phase mean narrows this to 0.75 or 1.0. The one tip that
  departs from this is pad_tread at 36 mm, with 0.25: of the four phases only one held.
- Sponge: every tip holds it (2 x 0.8 x 10 N against 0.12 N).
- Wipe hold, pipe: the cloth slips under every tip (6 to 8 % of the tip's travel). The tip-cloth
  and cloth-pipe friction are both 0.6 (media priority), and the pipe carries the press plus the
  cloth's weight.
- Wipe hold, bowl: the cloth follows 55 to 76 %, because the block pad bridges the bowl on its
  corners and the drag carries it. Over tip length (20 to 50 mm in 2 mm steps) the bowl value
  moves by up to +-0.07 between neighbours without a trend: for pad_miura box it ranges from
  0.600 to 0.756, for pad_plain from 0.604 to 0.733. That spread is the contact layout, not
  friction.
- Box pad_miura at 36 mm and pad_plain at 36 mm agree within 0.008 on every media number. They
  differ on the plane only through pad_plain's fillet. The box model cannot separate the Miura
  face from a plain pad, which is what the first stage implies.
- Panels: on the 6.24 N mm/rad creases with the backing as stop, the media numbers equal the
  box's within 0.07 per surface and 0.04 in the hold mean. On the plane the hinged rows lower the patch (144 against 188 mm^2 at the
  defaults) and the cells term at the defaults and at the high corner (0.74 and 0.61 against 0.93
  and 0.88), but raise it at the low corner (0.92 against 0.79).

So `options.media_fitness` stays off. With it on, the pick term adds 0.175 x 0.58 for every
pad_miura point, or 0.175 x 0.67 where phase 0 flips (0.42 for pad_tread at 36 mm), and moves
only with that flip. The hold term adds 0.175 x (0.30 to 0.41) and moves with the
contact layout. Neither separates a Miura face from a plain one at today's media models.

## 5. What the coupon and the template must provide for the switch-on

- `PadMiuraCAD.geometry(p)`:
  - `rows` as a list of (x_start, x_end) in mm along the tip, centred, +x distal (as
    `PadMicrospineCAD.geometry` rows). Rows given from the proximal face (all >= 0, reaching past
    L / 2) are shifted by -L / 2.
  - `stop_concave_deg` and `stop_convex_deg`, read as the fold stops.
  - A crease axis other than straight across needs its angle in the same dict.

  The bench switches to the template's rows and stops as soon as the class exists (`rows_source`
  says which).
- The rest fold (printed flat, or a TPU backing web with a set dihedral) and which row is bonded
  to the tip body. The model bonds the middle row, starts flat, and lets the backing stop the
  rows.
- `cad:` in `grammar/bricks/pad_miura.yaml`. The CAD then prices the part and the quick DfM runs,
  in place of the stand-in volumes.
- Coupon (c) as it stands counts fold cycles to the first failure. To fit
  `pad_miura_hinge_law.factor` it also needs the fold moment at a set fold angle (or a
  moment-angle curve) on one coupon per `hinge_t_mm`. The `coupons.yaml` entry is the
  cad-engineer's.
- Coupon (a) fits `pad_friction.pad_miura` on the panel material against microfibre, and
  measures the picks that the bench cannot resolve.

## Open points

- `options.media_fitness` is the orchestrator's call before `prereg-v1`, as is the full
  2,000-evaluation archive. The archive waits for the template.
- The media runs take 19.1 of the 19.5 s of a serial evaluation (0.4 s without them), most of it
  the five cloth picks. At 16 processes the 2,000-evaluation archive would take about 46 min,
  scaled from the 409.9 s for 300.
