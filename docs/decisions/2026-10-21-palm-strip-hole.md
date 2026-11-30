# 2026-10-21: palm tendon hole follows the route (strip routes)

Brick: `palm` (`biogripper/compiler/cad/hub.py:PalmCAD`, geometry change for `tpu_strip`
routes only). Decided by the cad-engineer (Opus) on the orchestrator's dispatch of 2026-10-21
(11:00), from "Open" in `docs/decisions/2026-10-21-strip-port-readiness.md`: the palm's 3.0 mm
tendon hole failed `strip_ports` for every strip design on a palm. Follows
`docs/decisions/2026-10-21-strip-in-round-channel.md`. No Qwen code.

## Change

- `effective.strip_hole_mm(route)`: for a `tpu_strip` route the strip the compiler cuts for the
  route's channel (`strip_section_mm`, as the spool gets it) needs a hole of its diagonal plus
  `STRIP_PLAY_MM` (0.15 mm) each side, rounded up to 0.01 mm: 3.93, 4.48 and 4.95 mm at 4.0,
  4.5 and 5.0 mm channels. None for a cord route.
- `effective.hub_context` passes `root_tendon_hole_mm` (one per finger, from its first route)
  only when a finger has a strip route; a cord design's hub context is unchanged.
- `PalmCAD.tendon_hole_mm(p, i)` and `tendon_holes(p)`: 3.0 mm (`TENDON_HOLE_MM`) unless the
  context gives a size; same position as before (inward of the pocket centre by depth / 2 -
  `root_channel_depth_mm`).
- Wall rule (`PalmCAD.tendon_hole_walls`, in `check`): a widened hole keeps 0.8 mm
  (`HOLE_WALL_MIN_MM`) to the root's two insert bores, the wrist tendon holes and, without the
  bay (14 mm plate), the mount-side insert bores; with the bay those sit in the drum's floor,
  below the hole. Cord holes are not checked (unchanged geometry).
- `readiness._strip_route_ports` (sim-engineer's rule, one line): reads the hole the palm cuts
  (`PalmCAD.tendon_hole_mm` with the compiler's hub context) instead of the constant.

## Evidence

- Byte identity: the hub STLs of the eight `tests/fixtures/*.json` (all cord) and of four
  tendon-wrist variants: 12 of 12 sha256 identical; every other STL too (491 of 491).
- `vertebral_3finger` with 4.5 mm strip routes (design a5be6a6cd8bb), whole design compiled:
  `biogripper readiness ... --no-ik` gives `strip_ports pass`, 3 strip tendons through 81 ports,
  smallest margin 0.002 mm (the 4.48 mm palm hole against the 4.478 mm the 3.9 x 1.5 mm strip
  needs). Its `compile` exits 3 for vertebra checks of that stand-in (tapered distal segments
  too small for a 4.5 mm channel), not for the palm.
- Blind stream (seed 1001, 2,000 draws): 2,000 valid before and after, no design_id changed;
  the wall rule rejects no derived design. A first version also checked the mount inserts
  under a bay and rejected 28 strip designs; those inserts are 14 mm or more below the hole.

## Tests

`tests/cad/test_palm_strip_hole.py` (6): hole per channel and per root; cord fixtures get no
hole context and 3.0 mm; the strip palm removes the extra hole volume, keeps its walls and
passes the check (walls listed with and without the bay); an oversized hole fails the wall
rule. `tests/critics/test_strip_ports.py`: the compiled strip finger now passes at the palm
(the test that pinned the failure is replaced) and a palm built for cord routes still fails a
strip, named with 3.00 and 4.48 mm.
