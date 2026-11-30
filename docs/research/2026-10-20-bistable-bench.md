# tip_bistable bench and the pad_core stiffness review

Sim-engineer (Opus), 2026-10-20, on the orchestrator's dispatch of 11:30 (CPU only, 12 processes,
no Qwen, no GPU). Follows `docs/decisions/2026-10-20-tip-template-fixes.md` (sections 2 and 3, the
orchestrator's decisions). bench.yaml stays version 5: both new options are off, and the committed
archives in `experiments/bricks/<family>/` are untouched.

Code: `biogripper/sim/bench.py` (`bistable_geometry`, `pitch_locked`, `core_press_nmm`, the leaf
in `tip_model` and `_drag`, the core section in `_pad_cells`), `experiments/bricks/bench.yaml`
(`tips.options.pitch_lock_exempt`, `tips.options.bistable_leaf_travel`), tests
`tests/sim/test_bench_bistable_locked.py`, runs `scripts/bistable_bench_candidates.py`.

## 1. core_stiffness review (pad_core)

The law is a beam model that matches the redrawn profiles. Every lamella sheet and every auxetic
rib run is a beam of width W (16 mm), clamped at the base and guided at the skin, with axial
E t W / l and transverse 12 E I / l^3 = E W t^3 / l^3. With the skin free to shift, the normal
stiffness is ka kt / (ka sin^2 a + kt cos^2 a). The lamella sheet length is hc / cos a, with
a = 45 deg and t the perpendicular thickness. A rib run is hc / runs / cos a long and the runs act
in series. That holds because the mirror symmetry at each kink fixes the kink's rotation and
leaves it free to move sideways. Units: E in MPa (N/mm^2) and lengths in mm give N/mm. The cells
get k_nmm x 1000 N/m in MJCF. I checked both cores by hand in the tests.

Numbers at E 26 MPa, factor 1, on the 18 x 16 x 10 mm pad:

| Core | Parameters | k (N/mm) | Members, lean |
|---|---|---|---|
| lamella | defaults (pc_lamella) | 8.70 | 5 sheets, 45 deg, hc 4.4 mm |
| auxetic_rib | 6 mm cells (pc_auxetic) | 56.6 | 4 ribs, 2 runs, 35.0 deg |
| auxetic_rib | defaults, 3 mm cells | 202.6 | 6 ribs, 2 runs, 21.9 deg |
| buckling_post | defaults (pc_post) | 661.8 | 4 posts plus end blocks (359 N/mm) |

The 57 N/mm in the dispatch is the pc_auxetic coupon at 6 mm cells, not the default. The defaults
give 203 N/mm. The order lamella < auxetic < post holds at both cell sizes. The old test
(`test_lamellae_bend_and_ribs_sit_between`) checked lamella < 0.1 post and auxetic < post. It never
checked lamella < auxetic or the values. `test_core_order_at_the_coupon_parameters` now checks
both, at the coupon parameters and at the default cell.

Two findings:

1. The bench section was not passed in. `_pad_cells` built its cells on the bench section
   (bench.yaml `width_mm`, `height_mm`) but passed the raw parameters to `core_stiffness`, which
   then used the template's 16 x 10 mm defaults. The numbers match today only because bench.yaml
   uses the same section. Fixed: the bench section is passed in. Test:
   `test_bench_core_uses_the_bench_section`. No archive value changes.
2. The press coupon is not a free-shift test. All lamella sheets lean the same way, so a press
   pushes the skin distally by Kns / Kss = 0.97 of the normal travel. On the coupon's flat tile,
   friction resists that shift. Coulomb sliding gives k_free / (1 - mu Kns / Kss); a stuck skin
   (mu >= 0.97) gives every sheet's axial stiffness. For the lamella that is 8.7, 12.3, 20.7 and
   135.9 N/mm at mu 0, 0.3, 0.6 and 1.0. The mirrored ribs and the upright posts do not push the
   skin, so friction does not change them. New: `core_press_nmm(cs, mu)` and the bench metric
   `core_press_platen_nmm` (at pad_friction, 0.6: 20.7 N/mm). Fitting
   `pad_core_stiffness_law.factor` to `total_nmm` on a tile at mu 0.6 would give about 2.4 for the
   lamella when the true value is 1. The fit should compare the measured slope with
   `core_press_nmm` at the measured friction, or the press should run through a PTFE film. This
   needs a protocol line in `coupons.yaml` `coupons.pad_core.measure` from the coupon owner. The
   drag bench keeps the free-shift value, because its skin slides.

## 2. tip_bistable: pitch-locked bench and leaf travel

Implemented (both options off in version 5):

- `tips.options.pitch_lock_exempt: {enabled}`. A brick whose YAML declares
  `bench: {pitch_holdoff: exempt}` (only tip_bistable) runs its plane and textured drags with the
  pitch hinge removed (`tip_model(lock_pitch=True)`, the pad welded to the press slide), so the
  crown face is dragged flat.
- `tips.options.bistable_leaf_travel`. `pad_plus_rise` is the version-5 behaviour: the crown sinks
  2.24 mm until it is level with the frame ends. `inversion` follows the printed part
  (`bistable_geometry`, checked against the built template): when the arch inverts the crown moves
  2 x rise = 1.47 mm and stays pad - rise = 0.76 mm proud of the blocks. In `inversion` mode both
  ends of the travel are hard stops (`solreflimit 0.002 1`). With the version-5 soft limit, the
  snap force pushed the crown 0.04 to 0.44 mm past its rest when snap_n was 6 to 10.
- Metrics: `pitch_locked`, `leaf_travel_limit_mm`, `leaf_travel_mode`, `leaf_travel_plane_mm`,
  `leaf_travel_textured_mm` and `leaf_snapped_plane`.

Archives: 2,000 evaluations, seed 6001, 12 processes, about 8 s each. The brick has 30 parameter
points (snap_n 1 to 10 x three materials), 24 of them valid; snap_n 1 and 2 give leaves under the
0.8 mm wall. Every run enumerates all 30.

| Archive | Folder | Elites | Coverage | QD | Best | Invalid of 2,000 |
|---|---|---|---|---|---|---|
| committed (v5, old infill law) | `experiments/bricks/tip_bistable/` | 2 | 0.031 | 1.745 | 0.875 | 56 |
| v5 bench, today's cost law | `_candidates/tip_bistable-v5-today/` | 2 | 0.031 | 1.593 | 0.800 | 41 |
| hinge, inversion travel | `_candidates/tip_bistable-hinge-inversion/` | 2 | 0.031 | 1.522 | 0.800 | 251 |
| locked, inversion travel | `_candidates/tip_bistable-locked/` | 2 | 0.031 | 1.602 | 0.801 | 272 |
| locked, material frozen at tpu95a | `_candidates/tip_bistable-locked-tpu/` | 2 | 0.031 | 1.466 | 0.733 | 379 |

The invalid counts differ because the emitter revisits invalid points from different archives.
They measure the search, not the brick.

What the elites look like:

- Committed: (1, 2) tpu95a with snap_n 6, and (1, 1) tpu95a with snap_n 4. Both rest on the 20 deg
  pitch stop with a patch of 32 to 35 mm^2 (one crown row plus a frame edge) and cells term about
  1.0. The committed best is 0.875 rather than 0.733 only because the archive predates the
  per-material default infill (`docs/decisions/2026-10-20-default-infill.md`).
- Locked: (3, 1) pla with snap_n 3, and (3, 2) pla with snap_n 4. The crown is flat on the plane,
  the patch is the crown alone (24 cells, 96 mm^2), the leaf is inverted (1.47 mm) and the frame
  never touches. Every valid point has d1 = 96 and cells term 1.0. d2 separates snapped leaves
  (snap_n 3 to 5: 0.76 to 0.86, frame ends 0.76 mm up catching the 1 mm ridges) from leaves that
  hold (snap_n 6 to 10: 0.68 to 0.70). The fitness range of 0.732 to 0.801 is the cost term alone:
  PLA, then PETG, then TPU.
- With the version-5 travel and the pitch locked, snap_n 4 lands the frame ends after the snap
  (d1 142 mm^2, loaded fraction 0.63). This is the artefact the orchestrator listed;
  `test_locked_snapped_crown_is_the_only_contact` covers it.

The material is not modelled. The template sets the leaf thickness from snap_n alone
(0.5 + 0.1 snap_n mm, a law for TPU after `blk_flytrap_lobe_fdm_printed_in_tpe`), and the bench
uses snap_n as the snap force whatever the material. At the same thickness, a PETG or PLA leaf is
77 or 135 times stiffer (E 2000 and 3500 against 26 MPa, params.yaml), so it would not snap at 5 N.
Inverting the arch strains the leaf surface by about t / R: 5.4 % and 6.1 % at snap_n 3 and 4
(R 14.7 mm). params.yaml has no yield strain; the PLA and PETG leaves need a check against
datasheet values before anyone treats them as bistable. The locked archive's PLA elites win on
cost through a material effect the bench does not simulate.

## 3. Recommendation for bench.yaml version 6

1. Use the locked variant as tip_bistable's entry: `pitch_lock_exempt: {enabled: true}` and
   `bistable_leaf_travel: inversion`. It removes the stop riding and the frame contact after the
   snap. Its d1 is then the crown's real patch, and its d2 reflects snap versus hold at the 5 N press.
2. In the same version, freeze `material` at tpu95a for tip_bistable (`search.frozen`). The
   cad-engineer would lift that once the template's snap law takes the material. Archive: 2
   elites, coverage 0.031, QD 1.466, best 0.733, coupons snap_n 3 and 4 in TPU 95A.
3. Under the locked variant, the fitness is 0.7 + 0.3 (1 - cost), constant across the brick. It is
   not comparable with the flat pads, which are dragged on the hinge. The family's coupons should
   come from the cells (snap or hold), not from the fitness. What the cards claim, a snap pinch on
   limp sheets or a cloth cusp, needs a pinch bench; that is outside this pass.
4. The leaf's hard stop and the inversion travel change the version-5 numbers only when the
   option is on. The committed tip_bistable archive should be re-run with version 6 alongside the
   other tips (seed 6001, about 8 s).
