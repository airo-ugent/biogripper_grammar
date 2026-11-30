# 2026-11-11: `pad_plain` tendon channel through the tip, with a bead seat

Brick: `pad_plain` (template `biogripper/compiler/cad/tips.py:PadPlainCAD`, YAML
`grammar/bricks/pad_plain.yaml`): three new parameters and, when a design sets `tendon_exit:
through`, a geometry change at the tip's distal end. The default `blind` keeps every existing
design's geometry. New design: first finger v3 with the through channel, **aa1cd0703174** (parent
13b4990c960c, `tests/cad/data/first_finger_v3_aa1cd0703174.json`). The other tip bricks are
unchanged. Decided by the cad-engineer (Opus) on the orchestrator's dispatch of 2026-11-11 (branch
`tip-through-channel`, from 10:00 CET), revised the same morning on the orchestrator's review (the
first version made `through` the default; see Alternatives). Open to change by Francis. Nothing was
sliced or printed here.

## Why

Bench build of first finger v3 (design 13b4990c960c, 2026-11-10,
`experiments/calibration/first-finger-v3-bench-curl-2026-11-10/README.md`):

- The tip's tendon channel was blind: `_pad_body` cut it half the pad deep (9 mm of the 18 mm tip),
  as every tip since `docs/decisions/2026-10-14-task-12-templates.md`, where the chain's tendon was
  meant to end on the last segment (`anchor_segment`). Raman drilled it through and anchored the
  tendon with a melted bead on the tip's distal face; the bead held through three curl runs.
- The bead sat on the face, on the edge of the distal fillet. A seat makes the anchor a printed
  feature: the bead sits below the surface, does not snag in a cleaning task and bears on a defined
  shoulder.

## What changed

`pad_plain` only (`PadPlainCAD.through_exit = True`; every subclass, `pad_scales`, `pad_pocket`,
`pad_bristle`, `pad_microspine`, `pad_tread`, `pad_miura`, `pad_core`, `tip_bistable`, keeps the
blind hole through `__init_subclass__`; `tip_nail_scoop` and `tip_corner_scraper` are separate
classes and unchanged):

| Parameter | Range | Default | Drawn | Meaning |
|---|---|---|---|---|
| `tendon_exit` | blind, through | blind | no | blind: the hole half the pad deep (every design before 2026-11-11); through: channel to the distal face and the seat |
| `seat_mm` | 2.0 to 4.0 | 3.0 | no | counterbore diameter (for a 2 to 3 mm bead) |
| `seat_depth_mm` | 1.0 to 4.0 | 2.5 | no | from the distal plane x = L/2 |

The channel diameter stays the route's `channel_mm` (1.0 to 5.0 mm, `route.yaml`), which the
compiler passes to the tip; a tip-side channel parameter would let the two disagree.

Geometry (`tips.tendon_exit`, part frame, +Z the contact face):

- The channel (`channel_mm` at `wall_mm` under the contact face, as before) runs from the proximal
  to the distal face.
- Seat: a counterbore of `max(seat_mm, channel_mm + 0.6)` (a 0.3 mm shoulder each side, where the
  bead bears), `seat_depth_mm` deep. It keeps 0.8 mm (the YAML `min_wall_mm`) to the contact face:
  with the 1.2 mm roof over a 1.5 mm channel it moves 0.35 mm dorsally, and it still holds the
  whole channel mouth while `wall_mm` >= 0.8 (shift <= (seat - channel) / 2).
- Reduced to fit: diameter to `W - 1.6` and `H - 1.6`, depth to stop 0.8 mm distal of the pin
  hole. `check()` reports a reduction as a geometry warning ("reduced to fit"), never an error, so
  no design that validated before fails now. No seat at all when even `channel_mm + 0.6` does not
  fit; the channel then exits flush.
- Ports (through): `tendon_in` loses `blind_mm` and gets `exit: through`; a new `tendon_exit` port (kind
  `tendon_anchor`, so the readiness channel and strip rules, which read kind `tendon`, see no new
  port) on the distal face with `seat_mm`, `seat_depth_mm` and `seat_centre`.

First finger v3 tip of aa1cd0703174 (7.0 x 8.0 x 18.0 mm, 1.5 mm channel): channel centre 1.95 mm under the
contact face; seat 3.0 mm, 2.5 mm deep, centre 2.30 mm under the contact face; 0.8 mm roof, 2.0 mm
side walls, 4.2 mm of wall from the seat to the dorsal face. Clearances: the seat floor is 12.3 mm
distal of the tip pin hole's edge; the channel passes 2.1 mm over the pin hole as before; the
return strip's yoke reaches about 3 mm distal of the pin centre on the dorsal side and the side
faces, about 3.8 mm short of where the new channel length starts (the old blind end) and 10.3 mm
short of the seat floor; the tip's side bridges are at its
proximal face, 15.5 mm from the seat. The roof over the seat is 0.8 mm under the flat contact face
and thins into the distal fillet (r 2.1 mm) over its last 1.5 mm or so: a feather edge the slicer
partly drops, cosmetic in TPU.

## Alternatives

- **Keep the blind channel** and drill on assembly. Works (2026-11-10), but it is a manual step
  with a drill in TPU, the drill can wander off the channel axis, and the bead sits on the fillet
  edge where a wipe catches it. A grammar-compiled finger should assemble without machining.
- **Side exit** (channel turning out through a side face or the contact face before the end).
  The tendon would leave the mid-plane at the anchor (a torsion on the tip under load) or bend
  over a TPU edge under the full tendon force, and a contact-face exit puts the bead where the
  tip touches the surface. A dorsal exit crosses the pin hole and the strip's yoke.
- **Angled exit to the face centre** (a kink to bring the seat away from the fillet). More wall
  round the seat, but the tendon bears on the kink, and threading the line from the tip end, as
  the guide does, gets harder.
- **A seat on every tip brick.** The subclasses carry a relief, a pocket, spines or wires near
  the end (`pad_tread` stops its channel 0.8 mm before the relief on purpose); each needs its own
  check. Left to a later entry per brick if a design uses one.
- **Default `through`** (the first version of this entry, commit 6fab163): no new design_id for
  the first finger, but every existing `pad_plain` design would compile to new geometry under its
  old id. Rejected on the orchestrator's review for traceability: a printed part traces to a
  design_id (CLAUDE.md), and the chain printed on 2026-11-09 for 13b4990c960c is blind; it also made
  the `pad_plain` per-brick archive drift (its committed best elite 0.949938 against 0.948841 on
  the through channel, the bench pricing mass from CAD volume and area). With the default `blind`
  a design opts in and gets its own id.

## Affected designs and coupons

None. No design file, coupon or archive sets `tendon_exit`, so all of them keep their geometry
byte for byte, and design_ids are unchanged (`drawn: false` also keeps the blind sampler stream,
mutations and per-brick genomes). Checked on 13b4990c960c: compiled before (a3b9992) and after,
every STL is byte-identical (`tests/cad/test_tip_through_channel.py` pins the sha256 of its
`f0_chain00.stl`). The `pad_plain` per-brick archive and the tips-bench test of its committed elite
(0.949938) reproduce as before.

The one new design is aa1cd0703174: 13b4990c960c with `tip.params.tendon_exit: through` on its
three fingers, provenance `human`, round 0, parent 13b4990c960c. Against its parent only
`f0..f2_chain00` differ; root, return strip, spool, hub and mount STLs are byte-identical.
`f0_chain00` volume 19,560.7 to 19,531.9 mm3, mass in `compile.json` 14.998 to 15.044 g (the mass
model counts the extra channel and seat wall). The next first-finger build uses it; the parts
printed so far are 13b4990c960c (the chain plate of 2026-11-09 was printed from ac1f4f7a1a4c, the
same chain) and keep the drill-through step of the guide.

Designs a future round might want to move to `through`, each with a new id: the other `pad_plain`
designs with a tendon (the test fixtures and the archived probe designs, 43 ids in all, listed in
the first version of this entry, commit 431ae4d).

## Simulation

No MJCF change. The MJCF builder anchors the tendon on segment `anchor_segment` (10, the last
vertebra), not at the tip's distal face, so the sim tendon does not cross the last joint (vertebra
to tip) as the bench tendon does since 2026-11-10. Resolved 2026-11-11: the model has no tip
joint at all (11 hinges for 12 flexures), so the anchor is correct as built; the missing tip
hinge goes into the G1 calibration re-run (`2026-11-11-mjcf-tip-joint-deferred.md`).

## Checks

- 13b4990c960c compiled before (a3b9992) and after: all 14 STLs byte-identical.
- aa1cd0703174 against 13b4990c960c: only `f0..f2_chain00.stl` differ. `f0_chain00` watertight,
  one body, valid, bounding box unchanged (107.9 x 20.0 x 24.5 mm). Exact difference on the STEP
  solids: nothing added, 28.85 mm3 removed, all of it within x 44.95 to 53.95 mm and z 8.45 to
  11.45 mm of the part frame (the tip's distal 9 mm, the flexion side).
- `PadPlainCAD.check` on the aa1cd0703174 tip with the compiler's context: no message.
  `validate`: the same single warning as its parent (palm XL330 bay).
- Pinned test updated: `tests/cad/test_pad_core.py` (the `pad_plain` parameter set, now 7 of at
  most 8).
- Tests: `tests/cad/test_tip_through_channel.py` (the default is blind with the old ports;
  13b4990c960c's chain byte-identical to a3b9992; aa1cd0703174 differs from its parent only in the
  chain, watertight, open along the channel to the distal face; with `through`: channel open to the
  distal face, seat radius and floor, the seat at all 16 range corners clear of the pin hole and
  the faces with warnings only, a one-piece chain whose difference lies in the tip's distal half;
  YAML ranges and default).

## Figure

`docs/decisions/fig/2026-11-11-tip-through-channel.png`: `f0_chain00` of 13b4990c960c (blind) and
aa1cd0703174 (through), mid-plane section through the last three vertebrae and the tip, and a cross-section through
the seat 1.25 mm inside the distal face (`scripts/tip_channel_section.py`).

## Open points

- The static pull test and the next build decide the tendon line; with 0.7 mm nylon the 3.0 mm
  seat takes a 2 to 3 mm bead as well. A liner in the 1.5 mm channel would need a larger
  `channel_mm` on the route.
- The sim tendon anchor: closed, see `2026-11-11-mjcf-tip-joint-deferred.md`.
- Seats on the other tip bricks, if a built design uses one.

## Files

- `biogripper/compiler/cad/tips.py`, `grammar/bricks/pad_plain.yaml`
- `tests/cad/data/first_finger_v3_aa1cd0703174.json`
- `tests/cad/test_tip_through_channel.py`, `tests/cad/test_pad_core.py`
- `scripts/tip_channel_section.py`, `docs/decisions/fig/2026-11-11-tip-through-channel.png`
- `hardware/assembly/first-finger-ac1f4f7a1a4c.md` (next build aa1cd0703174; tendon line, step 6,
  spool, pretension, curl test)
