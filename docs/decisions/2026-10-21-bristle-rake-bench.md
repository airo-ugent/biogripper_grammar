# 2026-10-21: pad_bristle `rake_deg` on the tips bench (the rake pair)

The sim-engineer (Opus) decided this on the orchestrator's dispatch of 2026-10-21, for the
batch-4 merge variant `rake_deg` 0 to 40 (default 0) of `pad_bristle`
(`docs/decisions/2026-10-21-promotions-batch-04.md`, "pad_bristle (6)"). Its source is
`blk_backward_raked_bristle_friction_diode`, rank 1: the earthworm ventral setae friction diode
(Lumbricidae; 45 deg in Zhou 2017, TPU A70 clamp feet in Das 2025). No friction value was
measured. CPU only. The entry sits under bench.yaml version 5, as `tips.bristle_rake`.

## Model

- The main runs (plane and ridge grid, distal-first, pitch hinge) are unchanged. They keep the
  bristle tips as rigid cells over their roots, so d1, d2 and the fitness do not depend on
  `rake_deg`. An absent `rake_deg` is 0 (`bench.bristle_rake_deg`).
- The rake pair adds metrics only, from `tip_model(bristle_rake=True)` and
  `_bristle_rake_cells`:
  - Each bristle of the plain bed (same field, pitch and diameter) is a cell on its own root
    hinge about the axis across the finger. It uses the format of the microspine cells.
  - The bristle leans `rake_deg` from the face normal toward proximal. Its tip sphere (radius
    d / 2) sits `bristle_h_mm` cos(rake) under the base and `bristle_h_mm` sin(rake) proximal
    of the root.
  - Hinge stiffness: the bristle is a round TPU 95A cantilever of free length h, with tip
    stiffness 3 E I / h^3 and I = pi d^4 / 64. The hinge therefore carries 3 E I / h N mm/rad,
    with E 26 MPa from params.yaml (`source: default`). At the defaults (d 0.8, h 5) that is
    0.314 N mm/rad.
  - The hinge range runs from 45 deg past upright to flat. The base face carries 2 mm cells that
    touch only when the field lies flat.
  - The pad is welded to the slide, as in the microspine pair. It is dragged distal-first (the
    tips trail and the field lays down) and proximal-first (the tips lead and stand up), on the
    plane and on the ridge grid. Friction is `pad_friction.pad_bristle`, 0.8.
- Metrics:
  - `lateral_to_normal_rake_<plane|textured>_<distal|proximal>_first`;
  - `anisotropy_bristle_<plane|textured>`, proximal-first over distal-first;
  - the carriage travel of each run;
  - `bristle_rake_deg`, `bristle_hinge_nmm_per_rad`;
  - `bristle_buckle_n`: the press at which the upright field folds in this lumped model, the sum
    over the bristles of k / h.
- MuJoCo friction is isotropic, and it has no fibre interlock or setae digging into a soft
  surface. Any anisotropy comes from the bristles bending.

## Numbers (registry with `rake_deg` added as the YAML will carry it)

| Field | rake_deg | Plane anisotropy | Ridge-grid anisotropy | Field buckles at |
|---|---|---|---|---|
| defaults (d 0.8, h 5, pitch 2, 16 mm) | 0, 10, 20, 30 | 1.000 | 1.000 | 3.5 to 4.1 N |
| defaults | 40 | 1.000 | 0.994 | 4.6 N |
| stiff (d 1.2, h 3) | 0 | 1.000 | 1.000 | 43.2 N |
| stiff | 20 | 0.927 | 1.080 | 46.0 N |
| stiff | 40 | 1.000 | 1.094 | 56.4 N |

- At the defaults the 5 N press exceeds the field's 3.5 to 4.6 N, so the field lies flat both
  ways. Every ratio is then 0.80, the friction coefficient, and the rake does nothing.
- A field stiff enough to stand under the press digs in on the ridge grid when dragged
  proximal-first: 0.793 against 0.734 at rake 20 deg, and 0.805 against 0.736 at 40 deg. On the
  plane both ways slide at mu, apart from the 0.927 at 20 deg. That value is stick in the
  proximal-first run (ratio 0.742, under mu), not a diode.
- The rake pair costs time. One serial pad_bristle evaluation at the defaults takes 1.82 s with
  the pair and 0.042 s without it. Over 2,000 evaluations on 16 processes that is about 230 s.

## Unchanged results

- 76 of 76 fixed points are identical to main at 2547884. That includes the 12 pad_bristle points
  from `experiments/bricks/pad_bristle/evals.csv`. Only the rake metrics are added. rake_deg 0
  and an absent rake_deg give the same fitness, d1 and d2 (pinned: defaults 0.823798, 28.0,
  0.619972), and at rake 0 the plane anisotropy is exactly 1.
- The committed pad_bristle archive predates the per-material default infill. Its d1 and d2 match
  today's code, and its fitness differs by up to 0.160 on main already.

## What the cad-engineer's variant must provide for the switch-on

- `rake_deg` in `grammar/bricks/pad_bristle.yaml` (0 to 40, default 0) and in `PadBristleCAD`:
  the bristles leaning proximally from their roots. If the template moves the roots instead of
  the tips, the bench needs the root and tip positions per bristle (a `geometry()` query).
  Otherwise `_bristle_rake_cells` keeps the plain bed's roots.
- The overhang limit of `orientation: bristles_up` stays in the template's check.

## Open points

- Whether the anisotropy should enter pad_bristle's d2 or its fitness is a question for the
  version-6 pass. As a metric, rake_deg is neutral in the search apart from its cost.
- The `rake_deg` drag test of the Task 18 coupon set measures the diode on microfibre and on a
  tile, both ways.
