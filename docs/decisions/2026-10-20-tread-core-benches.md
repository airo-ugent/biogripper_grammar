# 2026-10-20: tips bench for pad_tread and pad_core, frozen pad_plain keys

Decided by the sim-engineer (Opus) on the orchestrator's dispatch of 2026-10-20 09:20 (CPU
only), answering the "tips bench" sections of `2026-10-20-pad_tread-template.md` and
`2026-10-20-pad_plain-split.md`. Conventions: `2026-10-14-brick-benches.md`; pattern of
`2026-10-20-rolling-microspine-buckle-benches.md`. Open to change by Francis; the numbers freeze
with `experiments/bricks/bench.yaml` (now version 5) in `prereg-v1`. No code went through Qwen.

The earlier tip families are unchanged: the first two valid rows of the pad_plain, pad_scales,
pad_microspine, tip_bistable and pad_bristle archives re-run with this code match to 6e-7
(relative).

## 1. pad_tread (`_tread_cells`, `tips.tread`)

- Contact face on a 1 mm cell grid (`tread.cell_mm`; the 2 mm grid of the other pads
  under-resolves pitches under about 4 mm). Each cell is sampled at 3 x 3 points with the
  template's `PadTreadCAD.on_land` (geometry memoised per parameter set); `w` is its land
  fraction.
- Grooves at least one cell wide (`(1 - a) P >= 1 mm`) are resolved: a cell with `w >= 0.5`
  sits on the face, the others `relief_mm` above it (the groove floor), so a 1 mm ridge of the
  textured plane can drop into a groove. Narrower grooves leave every cell on the face (nothing
  at bench scale enters them).
- The patch area (d1) weights each contact cell by `w`: it is the land area in contact. At the
  defaults the sampled land fraction of the relief zone is 0.606 against the template's 0.60;
  at hex, P 1.2 it is 0.444 against 0.444.
- Friction `cal.pad_friction("pad_tread", p)`: `pad_friction.pad_tread` 0.6 times
  `pad_tread_friction_multiplier.<pattern>` (all 1.0, `source: default`), as `build_mjcf`.
- d1, d2 and the fitness by the group rule (plane run; d2 the ratio on the ridge grid).
- The ridge pair (metrics): the pad on its pitch hinge, dragged distal-first (the wiping
  stroke) over one ridge family at a time, ridges across the stroke and ridges along it
  (`_ridges(mode=...)`); `anisotropy_tread` = across / along; `carriage_travel_*_mm` says how
  far the carriage got. On the ridge grid the ridges along the drag always carry the pad, so
  `direction_deg` hardly moves the grid ratio (defaults 0.612 at 90 and 0 deg); with one family
  it does. A welded pad (as the microspine pair) rides on the 4.4 mm unrelieved pin zone, which
  always spans a 4 mm-pitch ridge, so no tread could drop: the pair keeps the pitch hinge (both
  runs go distal-first with the same pad, so the hinge biases neither).
- Example (ridge, P 4.0, c 0.6, relief 0.8): ridges across the stroke 17.3 at direction 90 (the
  lands lock on the ridges and the drag stalls) against 0.61 at direction 0; along the stroke
  0.60 both. A ratio well above 2 with a short carriage travel is a stall of a rigid pad on a
  commensurate rigid corrugation, not a friction value.
- MuJoCo friction is isotropic: every difference in the pair comes from lands and grooves
  meeting ridges. Wet friction, drainage and the TPU lands' compliance have no bench
  counterpart; the friction coupon (`coupons.pad_tread`) fits the multiplier.

## 2. pad_core (`core_stiffness`, `core_columns`)

- Stiffness from the profile (`PadCoreCAD.geometry`), E of TPU 95A (26 MPa, `source: default`)
  times params.yaml `pad_core_stiffness_law.factor` (1.0, `source: default`, new; the press
  coupon fits it). Every member between the dorsal base and the skin is a beam of width W
  clamped at both ends: axial k_a = E t W / l, transverse k_t = E W t^3 / l^3; with the skin free
  to shift along the pad its normal stiffness is k_a k_t / (k_a sin^2 a + k_t cos^2 a), a the lean
  from the face normal.
  - `buckling_post`: the n - 1 inner posts, upright (k_a); clamped Euler load 4 pi^2 E I / hc^2
    per post reported (`post_buckle_n`, 36.2 N at the defaults: the 5 N press does not buckle
    them).
  - `auxetic_rib`: as built, the material between two re-entrant cells is an upright column
    t wide at base and skin and t + 2 r at mid-height: k = E W 2 r / (hc ln(1 + 2 r / t)). It is
    stiffer than a post, not a bending rib; the template decision describes "ribs".
  - `lamella`: the inner sheets at 45 deg whose top meets the skin inside the core (the others
    run into the distal wall); bending dominates (5.2 N/mm for the four at the defaults).
  - End blocks (end wall, the solid left where the cells are centred, half a member): upright
    columns, tapered for the lamella's slanting ends (proximal 365 N/mm, distal 126 N/mm at the
    defaults).
- Winkler bed: the end blocks over the 2 mm cell columns they lie under (by overlap), the inner
  members' sum spread evenly over the core span between them, each column split over its cells.
  Each cell is a body on a normal slide (range 0 to hc) with its share, critically damped with
  the armature 4 k dt^2 (numerical). The skin is rigid between members (span one cell) and does
  not bend over the pad: the bench pad conforms more than the printed one.
- Defaults (lamella): total 496 N/mm, 99 % in the end blocks; on the plane the press goes
  through the end columns (patch 78.9 mm^2, cells above half the mean 0.58); buckling_post
  662 N/mm spread (160.7 mm^2, 0.68); auxetic_rib with 4 mm cells 718 N/mm (138.8 mm^2, 0.79).
  At 5 N the deepest cell travels 0.02 mm: no core conforms to the 1 mm ridges at the bench
  load, so d2 hardly separates the cores.

## 3. Frozen keys (`search.frozen`)

`bench.yaml` `search.frozen: {pad_plain: [infill_pct, skin]}`; `ParamSpace.from_spec(spec,
frozen)` holds them at the YAML default (15, none) for every family that lists keys
(`brick_qd.frozen_params`), and an unknown key raises. pad_plain's search space is then the two
parameters of its archive of 2026-10-14 (length_mm, material), so that archive stands: the
bench assumed infill 15 when the key was absent.

## 4. Archives (seed 6001, 2,000 evaluations, 12 processes)

| Family | Invalid | Elites | Coverage | QD score | Best | Coupon cells | Wall s |
|---|---|---|---|---|---|---|---|
| pad_tread | 67 | 18 | 0.281 | 16.33 | 0.970 | (0,1) (0,7) (4,2) | 497.6 |
| pad_core | 0 | 11 | 0.172 | 9.16 | 0.973 | (1,2) (7,1) (4,1) | 117.4 |

- pad_tread: 1,933 valid; patch 0.6 to 154 mm^2 (d1 bins 0 to 4), grid ratio 0.42 to 18.6 (81
  evaluations above 1: stalls on the grid); median fitness by pattern 0.861 (hex_channel), 0.868
  (knurl), 0.855 (ridge). Elites' `anisotropy_tread`: six at 28 to 33 (stalls across the
  ridges), twelve at 0.72 to 1.30. Invalid: DfM thickness under 0.8 mm (lands cut by the zone
  border, the template's open point). Coupons: hex_channel P 4.44, relief 1.6, c 0.3, 10 mm,
  direction 0; knurl P 3.91, relief 1.52, c 0.3, 10 mm, direction 0; ridge P 2.77, relief 0.86,
  c 0.90, 32.3 mm, direction 58.
- pad_core: 2,000 valid; patch 32 to 266 mm^2, grid ratio 0.48 to 0.98; median fitness 0.569
  (lamella, the end blocks carry the press), 0.792 (auxetic_rib), 0.800 (buckling_post). Coupons:
  buckling_post 8 mm, cells 6.0; buckling_post 30 mm, cells 4.43, walls 1.21; auxetic_rib 20 mm,
  cells 2.0, walls 1.24. No lamella among the coupons (fitness under 0.7 of the best);
  `coupons.yaml` `coupons.pad_core` (cad-engineer) carries pc_lamella for the press.

## Open points

- Tips group, both new families and the old ones: the best elites are the shortest pads
  (8 to 10 mm) riding on their distal edge at the 20 deg pitch stop. The friction moment arm
  mu H (0.6 x 10 mm = 6 mm) exceeds the half-length, so the drag tips them; few cells touch, all
  alike, and the cell-uniformity term (0.7) scores them near 1 (pad_plain's best: 8.0 mm, pitch
  19.9 deg, 0.968; pad_tread's: 10 mm, 20.0 deg, 0.970). A tips fitness that counts the patch,
  or a pitch hinge stiff enough to hold the pad flat, is the orchestrator's call before
  `prereg-v1`; it changes every tip archive.
- pad_tread: a rigid pad on a rigid corrugation either rides on the crests or locks (ratios 17
  to 18); the coupon on cloth decides whether the across-the-stroke tread matters, and fits the
  multiplier. d2 keeps the group's ridge grid, where the direction hardly matters.
- pad_core: the Winkler bed gives every core more conformity than a bending skin allows, yet at
  5 N the deepest cell moves 0.02 mm (end blocks 99 % of the lamella pad's stiffness): the
  bench load does not reach the core's compliant range. The press coupon (to 2 mm or 15 N) and
  the factor fit decide; a contact on a bowl or pipe, not a plane, would show the cores apart.
- auxetic_rib as built is a waisted column, not a bending rib; that is a template question for
  the cad-engineer.
