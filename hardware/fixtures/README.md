# Fixtures for the cleaning task set

`fixtures.yaml` (plan Task 19, version 1, 2026-10-20) is the design of every physical fixture and
medium of the twelve pairs: dimensions, material, mass, mounting on the fixture plate, position
tolerance, dot pattern and stencil, the cleaning criterion that `biogripper trials coverage`
reads, and a source per number (`spec 6.1`, `tasks.py`, `catalogue`, or `assumption` with the
reason). Its `twin:` blocks are the digital twins that `biogripper/sim/tasks.py` reads under
`FIXTURE_GEOMETRY = "twin"`; the default stays `"placeholder"` until the switch is pre-registered.
`procurement.md` is the buying list and the printed fixtures with slice estimates;
`scripts/fixtures/printed_fixtures.py` writes their first-cut STLs. Per-session measured poses on
the robot live in `experiments/trials/fixtures.yaml` (spec 6.2); as-built dimensions and photos
go into `as-built.md` (plan Task 26).

## Layout

One 18 mm plywood plate (600 x 800 mm, the simulated table) clamped to the lab table, its top
level with the platform top (0.75 m by default, D6). Every fixture drops onto two 8 mm locating
pins at the work centre (0.45 m in front of the UR5e base axis), +-2 mm. The pad tray place
(0.45, -0.27) m is a tape outline; the brush station sits at (0.45, +0.27) m and stays in place
for the whole session. The overhead camera hangs 0.60 m above the work centre on a boom from the
plate's far edge.

| Pair | Fixture or medium | Key dimensions | Mounting | Pattern | Patch (cells) |
|---|---|---|---|---|---|
| S1 | glazed ceramic tile | 300 x 300 x 8 mm, 1.4 kg | 4 printed stops on the pins | 10 x 10 dots, 5 mm, 20 mm pitch | 20 x 20 cm (100) |
| S2 | stainless bowl | rim 240 mm, 60 mm deep, flat base 100 mm | printed cradle ring | dots on the projected 2 cm grid within 10 cm of the axis | disc r 10 cm (80) |
| S3 | PVC-U pipe d63 x 3.0 | 300 mm, axis 61.5 mm over the plate, 0.24 kg | printed cradle, two saddles, M4 from inside | 10 x 5 dots, 2 cm along the axis and 2 cm of arc | 20 cm x 10 cm of arc (50) |
| S4 | two S1 tiles at 90 degrees | crease at x = 0.55 m, wall face towards the arm | floor in stops, wall taped to 2 printed L-holders | 10 x 5 on the floor, 10 x 5 on the wall | 20 x 20 cm unfolded (100) |
| I1 | 50 mL self-standing tube | 30 x 115 mm, 15 g | tape outline, upright | none (hold) | - |
| I2 | 90 mm petri dish with lid | 90 x 15 mm, 20 g | tape outline, lid taped | none (hold) | - |
| I3 | 250 mL HDPE/PP bottle | 60 x 140 mm, ballasted to 90 g | tape outline, upright | none (hold) | - |
| I4 | stainless spatula | 200 mm (width and mass to measure) | 2 printed supports at y = +-0.08 m | none (hold) | - |
| M1, M2 | microfibre cloth | 200 x 200 mm, 12 g | flat / dropped from 10 to 30 cm | none | - |
| M3 | PU sponge | 100 x 70 x 30 mm, 12 g | tape outline | none | - |
| M4 | dish brush | 25 mm handle, 300 mm | tape outline, handle along y | none | - |

## Digital twins

`tasks.with_fixture_geometry(task, "twin")` (or `FIXTURE_GEOMETRY = "twin"`) builds S1 to S4 from
the YAML: tiles 8 mm instead of 10 mm; the bowl as a flat base plus a wall arc tangent to it
(rim 0.12 m, 0.06 m deep) instead of the 0.18 m spherical cap (4.6 cm deep); the pipe on two
saddles at y = +-0.13 m instead of one full-length block (pipe axis unchanged); the corner wall
standing on the plate with two holders behind it (crease unchanged). Instruments and media are
unchanged. Patches, cells and lanes are the same under both geometries. Tests:
`tests/sim/test_fixtures_twin.py` (scenes build with the arm, fixtures sit where the YAML says,
every raster sample lies on a fixture geom within 1 mm, the tray keeps 3 cm from every fixture
at every pose, the five poses per pair stay reachable for a 150 mm gripper).

Pose change from placeholder to twin (`tasks.poses(pair, geometry=...)`): S1 and S4 TCP 2.0 mm
lower (tile 8 mm), no axis change; S3 none; S2 TCP moved by up to 19.1 mm and the approach
axis up to 11.2 degrees steeper (the deeper wall). Reach errors for a 150 mm gripper: none under
either geometry.

Outcome change, control pinch `ee87183ac012`, 5 poses per pair
(`experiments/sim/2026-10-20-fixture-twin/surface-ee87183ac012.json`, `scripts/fixtures/twin_protocol.py`,
code cea5a96 plus this change): placeholder S1 5/5 (coverage 0.98), S2 3/5 (1.00, peaks 17 to 22 N),
S3 0/5, S4 0/5 (0.28), which reproduces the archived 2026-10-17 run; twin S1 5/5 (0.99),
S2 0/5 (0.71, peaks 58 to 65 N), S3 0/5 (identical), S4 0/5 (0.27). The bowl's depth and profile
decide S2. Probable cause, not verified: at the lane ends (10 cm from the axis) the 100 mm pad
reaches 15 cm from the axis, past the 12 cm rim, into the wall that the twin steepens to
81 degrees.

## Trial logistics

720 trials = 6 grippers x 12 pairs x 10; the draft (prereg section 8) blocks by gripper in six
half-day sessions of 120 trials and randomises pair and pose within a session. All times below
are estimates for planning (`source: assumption`), to be replaced by the pilot's stopwatch.

Fixtures in parallel: one work position, so one fixture on the plate at a time; the second copy
of every fixture and medium (spec 6.1) stays beside the plate as the spare and the drying
stencil. The brush station, the camera and the tray outline stay fixed all session.

Time per trial: surface 3.3 min (dots through the stencil 60 s, dry 30 s, before photo, pad pick
and wipe about 45 s with the 20 s raster, after photo, isopropanol clean 30 s, cloth back on the
tray 15 s); instrument 1.0 min; media 0.8 to 1.0 min. A session: 40 x 3.3 + 40 x 1.0 + 40 x 0.9
= 208 min of trials.

Swap time between pairs: lift off and drop on the pins, 15 s (tile, bowl, pipe, instrument or
medium on its outline) to 30 s (corner: floor tile and the wall with its holders). In a random
order of 12 pairs x 10 trials, 110 of the 119 transitions change the pair (1 - 9/119), so swaps
add about 35 to 40 min; with the 15 min pose check at the start (tape and photo), a session takes
about 4.3 h. Grouping trials by pair within a session cuts the swaps to 11 (about 5 min). Decided on
2026-10-23 (prereg item 11, silence rule): grippers interleaved within sessions, grouped by
pair; `biogripper trials order --seed 3001` writes the 720-trial order with 11 swaps per session
(`docs/decisions/2026-10-23-trial-order-generator.md`). Decided on 2026-11-03 (prereg item 29,
silence rule, `docs/decisions/2026-11-03-prereg-decisions-by-silence-2.md`): each gripper's trials
grouped inside a pair block; pairing by pose and repetition, not by session; and the gripper list
order frozen as follows (the input order of `biogripper trials order --gripper`, checked by
`trials.check_prereg_list`):

1. to 3. the three shortlisted designs, in the order of `experiments/shortlist-approved.md`
4. `rq85_stock` (Robotiq 2F-85, stock fingers, UR5e)
5. `dg2f_stock` (TESOLLO DG-2F, stock fingertips, UR5e)
6. `rm56s2b_hand` (Realman RM56S2B-2R hand, RM75)

At seed 3001 a session has 11 fixture swaps, 60 gripper changes and 16 to 22 changes between the
UR5e and the RM75 (`docs/decisions/2026-11-04-registrar-pass-3.md`); change times are for the pilot.

Consumables per session: cloths 10 (one per 5 wipes over 40 surface trials, plus one for M1 and
M2, one spare), machine-washed at 40 C without softener and dried 24 h, so 24 cover two sessions
in rotation and spares; a pilot check on S1 compares the coverage of wipe 1 and wipe 5 with one
cloth before the cloth rule goes into the pre-registration. Sponge 1 (dry, replaced per session).
Markers: about 4,000 dots per session, assumed 1 marker per session until the pilot measures it.
Isopropanol about 0.1 L.

## Questions for Francis (through the orchestrator)

Decided on 2026-10-23 by the silence rule (`docs/decisions/2026-10-23-prereg-decisions-by-silence.md`):
1 the real stencils follow the simulated patches (item 2); 2 the shallow serving bowl, 5 to 7 cm, with
the S2 lanes clipped inside the rim (item 3; `CLIP_LANES_TO_RIM` is on since 2026-10-23, 76 of 80 cells
sweepable, `docs/decisions/2026-10-23-s2-lane-clipping.md`); 3 a second fixed camera (item 15); 4 glazed
ceramic (item 16); 5 the 10 % ink threshold (item 14). The questions stay below as written for the
record. A later answer from Francis replaces an item before the `prereg-v1` tag.

1. Prereg question 6, surface patches. Today the code uses S1 20 x 20 cm (100 cells), S2 the
   cells within 10 cm of the bowl axis (80), S3 20 cm along the axis by the upper 10 cm of arc
   (50), S4 20 cm along the crease by 10 + 10 cm (100). A 20 x 20 cm patch cannot fit S2 (its
   corners lie 14.1 cm from the axis of a 24 cm bowl) or S3 (half the pipe's circumference is
   9.9 cm). Proposal: the real stencils follow the simulated patches (P5 to P8 in
   `procurement.md`), so H3 compares the same areas; the alternative, a 20 x 20 cm patch, needs
   a bowl of at least 32 cm and has no solution on a 63 mm pipe.
2. The bowl's depth and profile are not in the spec and decide S2 (the control goes from 3/5 to
   0/5 between the placeholder cap and the twin). Which bowl: a shallow serving bowl (5 to 7 cm,
   proposed) or a mixing bowl (10 to 12 cm); and should the S2 lanes be clipped so the pad stays
   inside the rim?
3. Camera views: the overhead camera sees the S3 rows at +-73 degrees of arc at 17 degrees and the
   S4 wall edge-on. Add a second fixed camera (side views at +-50 degrees about the pipe axis;
   one view on the corner bisector, offset to y = +0.30 m), or score S3 and S4 on the visible
   cells only?
4. "Laminated tile": a gloss glazed ceramic tile (proposed) or an HPL-faced board?
5. Cleared-cell threshold for the coverage script: 10 % residual ink area of the before photo
   (proposed), fixed at the coverage-script check of plan Task 26.

Spec and plan values that differ and stay as `tasks.py` has them until measured: I4 spatula
12 x 200 x 3 mm, 30 g (plan Task 19: 25 x 200 x 2 mm, 40 g); M4 brush 60 g (plan: 80 g); I3
90 g (spec) is a ballasted plastic bottle, not glass.
