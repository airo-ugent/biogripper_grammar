# Palm: each tendon hole under its own root's channel (2026-11-04)

Brick: `palm` (`biogripper/compiler/cad/hub.py:PalmCAD`, tendon holes; geometry change for
palms whose roots differ, no parameter or range change). Context: `effective.hub_context`.
Check: `assemble.palm_root_alignment`, run by `compile_design`. Decided by the cad-engineer
(Opus) on the orchestrator's dispatch of 2026-11-04, fault 1 of the two palm faults in
`docs/decisions/2026-11-04-coupler-strip-tendons.md`; open to change by Francis and Remko.
No Qwen code. Fault 2, holes outside
the bay opening, is not fixed here. It waits for the bay decision at Task 26 (numbers below).

## Fault

The palm cuts one pocket size for every root: the deepest first segment, the widest root, the
deepest channel (`hub_context`: `root_depth_mm`, `root_width_mm`, `root_channel_depth_mm` are
maxima). It placed every tendon hole for that deepest root, `rd / 2 - ch_depth` inward of the
pocket centre. The two root inserts sit at the pocket centre, so each root is bolted centred in
its pocket and its channel lies `(rd - H) / 2 + (ch_depth - ch_depth_i)` off its hole (H and
ch_depth_i are that root's own depth and channel depth). On design 16a9aed2c916 f0 was 4.73 mm
off its 4.58 mm hole, f1 0.25 mm (the channel term alone) and f2 1.93 mm.

## Options

1. **The hole follows the root (chosen).** Each hole goes under the channel of the root that
   the inserts hold centred: `rd_i / 2 - ch_depth_i` inward of the pocket centre. Only the hole
   moves. Pocket, inserts, root part and finger positions stay as they are.
2. **The root is placed so its channel lands on the hole.** The hole stays put and each
   shallower root shifts inward by `(rd - H_i) / 2 - (ch_depth - ch_depth_i)`. Its two insert
   bores move with it, so the pocket either leaves the root's gap on the outer side or has to
   be cut per root.

Reasons for option 1:

- `spacing_mm` keeps its meaning. It is the chord between root centres that `derive` couples
  (palm-fit entry), that `PalmCAD.check` tests the footprints at, and that the render and the
  designer use. Option 2 would move every shallower finger inward by up to 13.5 mm on the blind
  palms (the largest old miss), so 1,371 existing designs would build with a finger layout their
  JSON does not describe and their scores do not reflect.
- The change is smaller: one hole per root moves. Option 2 changes the insert pattern per root
  and the pocket's locating function, a print-relevant change to the screw interface.
- Fixture identity is the same for both, since only palms with unequal roots change.
- The cost is fault 2. Holes move outward, toward the pocket centre, so more of them lie outside
  today's bay opening: 1,045 palms against 649 with option 2. The bay (30 x 24 x 20 mm) holds no
  XL330 and gets resized at Task 26 anyway. With option 1 the bay is sized from where the tendons
  actually leave the roots; under option 2 the old 649 count would hold, but only by moving the
  fingers.

## Rule

- `hub_context` adds `root_depths_mm` (each finger's first segment height, `seg_h`) and
  `root_channel_depths_mm` (each `1.2 + ch / 2`, the root's wall plus half its route channel,
  as `FingerRootCAD` cuts it). It adds them only when some root differs from the pocket's
  maxima, so a palm with equal roots gets the context and the geometry it had. This is the same
  pattern as `root_tendon_hole_mm` (strip designs only).
- `PalmCAD.root_seat(p, i)` gives (depth with the 12 mm floor, channel depth) of root i, from
  those lists or else the pocket's values. `tendon_holes` places hole i at
  `rd_i / 2 - ch_depth_i` inward along the pocket's radial axis. `tendon_hole_walls`, and with it
  the strip-hole wall check, follows the moved holes. The pocket cut, the root inserts, the
  footprint, reach and overlap tests and the bounding box are unchanged.
- The validator reads the same context (`brick_contexts`), so validator and compiler agree.

## Check

`assemble.palm_root_alignment(d, reg, hub_params=None)` computes, per finger, where the root's
channel leaves its proximal face in the palm frame. It reads this from the root template
(`channel_ports` `tendon_in`, `dims` H), placed as the inserts place the root: centred in its
pocket at `rc`, turned by the finger angle plus `angle_deg`, flexion face toward the axis. It
does not use the hole formula, and it compares that point with `PalmCAD.tendon_holes`.
`compile_design` adds a geometry error, which fails `biogripper compile`:
`hub: f<i> root channel <m> mm off its palm tendon hole (<d> mm; tolerance <t> mm)`.

Tolerance `(hole - tendon) / 2`: the largest centre offset at which the tendon, centred in its
channel, drops straight through the hole without touching the hole wall. The tendon is the
0.7 mm cord or the strip's diagonal (`strip_section_mm`). This gives 1.15 mm for a cord in the
3.0 mm hole. For a strip it gives 0.15 mm (the `STRIP_PLAY_MM` the hole was sized with,
`docs/decisions/2026-10-21-palm-strip-hole.md`) up to 0.16 mm with the 0.01 mm round-up. After
the fix every miss is 0 to float precision, so the tolerance matters only for palms built
another way.

The render's palm mode (`scripts/assembled_render.py --palm`) measures the same miss from the
drawn tendon path. It still flags a miss over the hole radius, as before. Its new `holes` view
draws each palm hole as an orange ring just under the pocket floor and looks from below with
the palm hidden.

## Blind palms, seed 1001

`scripts/palm_root_holes.py` (2,000 draws, `sample_blind`, the registry as is). "Old holes"
drops the two new keys, so it is the palm as on main.

| | Old holes (main) | This branch |
|---|---|---|
| designs, rejected, ids sha256[:16] | 2,000, 0, 5f152705dc7fefc9 | 2,000, 0, 5f152705dc7fefc9 |
| palms (all with a bay) | 1,371 | 1,371 (all with per-root keys) |
| palms with a root channel off its hole over the tolerance | 1,196 | **0** |
| ... over the hole's radius (the coupler-strip entry's measure) | 1,020 | 0 |
| largest miss | 13.53 mm (87ca5d4229c5) | 0.00 mm |
| palms with a hole outside the bay opening (30.6 x 24.6 mm) | 649 | **1,045** |
| farthest hole edge from the palm axis, median (p10 to p90), max | 12.7 (8.1 to 17.9), 26.8 mm | 16.2 (10.7 to 21.5), 28.5 mm |

The coupler-strip entry counted 1,021 palms over the hole radius. The one-palm difference comes
from that count using the render's tendon-path start, not the template's port. This was not
traced further, since both counts are 0 after the fix.

On main, 1,045 palms already had a root channel exit outside the bay opening: the tendon left
the root there and then rubbed sideways to an inner hole. The fix makes the holes say so. For
fault 2 it makes the count worse (649 to 1,045) and the bay has to reach farther: hole edges up
to 28.5 mm from the axis, past the 50 mm drum's 25 mm radius in the worst palms. Remko's bay
call (Task 26) should size from the "this branch" row. On 16a9aed2c916 the strips now lean
53.5 / 43.6 / 48.2 degrees from the holes to the yoke at the render's 12 mm drop (about
44 degrees in the coupler-strip entry).

Validity and design_ids: no `derive`, validator rule or schema change. The blind stream is
identical (same sha, 0 rejected), so no moved strip hole broke the 0.8 mm wall check in these
palms.

## Fixture identity

Every `tests/fixtures/*.json` design and `tests/cad/data/coupler_strip_3finger_16a9aed2c916.json`
was compiled whole on main (1f73413, twice) and on this branch, and the STL bytes were compared.
327 parts in total. Main against main: 327 identical. Branch against main: 324 identical and 3
changed, all `hub`, all with equal volumes (a hole moved, nothing added):

- `blind_long_return_strip` (2ea185969dba): roots 20.03 / 12 (7.4 mm segment, floor) /
  21.96 mm, channels 4.46 / 1.4 / 2.47 mm. Old misses 0.97 / 3.45 / 0.99 mm, so f1 was over its
  1.15 mm tolerance.
- `rolling_contact_finger` (e8de08f1601e): roots 16 / 18 mm. Old miss 1.00 mm on f0, under the
  tolerance but rubbing.
- `coupler_strip_3finger_16a9aed2c916` (test data): old misses 4.73 / 0.25 / 1.93 mm against
  0.15 mm tolerances.

The other seven designs (equal roots, or no palm on `corner_scraper_finger`) are byte-identical.
No design JSON and no design_id changed.

## Figure

`docs/decisions/fig/2026-11-04-palm-root-hole-alignment-holes.png` (from below, palm hidden:
each root's channel with its strip inside its palm-hole ring) and `-iso.png` (assembled), design
16a9aed2c916, Mitsuba 3, 64 spp. Render check: 0.0 mm root channel to hole on all three fingers.

## Tests

`tests/cad/test_palm_root_holes.py` (11):

- the render design's old misses (4.73 / 0.25 / 1.93 mm) and zero after, with strip tolerances
  of 0.15 to 0.16 mm;
- the hole radius `rc - (h / 2 - 1.2 - c / 2)` at the finger angle for the 16 / 18 mm roots;
- six equal-root fixtures get no per-root keys and no miss;
- the cord tolerance is 1.15 mm;
- compile has no hole error now and three errors with the old context (f0 4.73 mm first);
- 150 blind draws at seed 1001 have no miss after, and over half of them had one before.

`tests/cad/test_coupler_strip.py::...16a9aed2c916...` (compile with `res.geometry == []`) now
also covers the check.

## Open

- Fault 2 (bay opening), Task 26: the numbers above.
- MJCF (sim-engineer, not changed here): `build_mjcf.finger` puts every finger at
  `spacing_mm / 2` from the axis. For three fingers the CAD radius is
  `spacing / (2 sin 60) = 0.577 spacing`, 15 % farther out. This predates this entry and is
  unaffected by it, since option 1 moves no finger.
- Palms without a bay (none in the blind stream) carry mount inserts in the plate. A moved
  cord hole is not wall-checked against them (cord holes never were). The closest a cord hole
  can come to a root insert is hypot(5, 2.3) - 1.5 - 2.0 = 2.0 mm, so the root inserts are safe.
