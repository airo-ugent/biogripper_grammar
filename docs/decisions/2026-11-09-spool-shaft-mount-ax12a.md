# 2026-11-09: spool `mount: shaft` for the horn-less AX-12A

Brick: `spool` (new parameter `mount`, a new geometry branch; the horn-mount geometry is
unchanged). The measured interface of the lab's AX-12A goes into a new mount table,
`hardware/servo-mounts.yaml` (`mounts.ax12a.shaft_mount`), which `kit.servo` merges. Design:
first finger v3 with the shaft mount, 13b4990c960c (parent ac1f4f7a1a4c). Decided by the
cad-engineer (Opus) on the orchestrator's dispatch of 2026-11-09 (branch `spool-shaft-mount`).
Open to change by Francis. Nothing was sliced or printed here.

## Why

The v3 spool (`docs/decisions/2026-11-03-vertebra-chain-integrity.md`) bolts to the AX-12A's horn
disc with four M2 on the 16 mm circle. Raman showed on 2026-11-09 in `#general` (thread
1794223785.014919) that the lab's AX-12A has no horn, only the bare splined output shaft. The
pulley he uses today, an orange 3D-printed toothed pulley, fits that shaft and is held by one
centre screw. The TPU chain and strip of v3 are printed (P1S,
`docs/decisions/2026-11-09-first-finger-tpu-on-p1s.md`); the PLA plate (root and spool) waits for
this change.

## Measurements (Raman, callipers, 2026-11-09 17:32 to 17:44, orange pulley, as printed)

| Feature | Value | Used as |
|---|---|---|
| shaft bore, on the servo face | 6.22 mm diameter, 4.08 mm deep | `bore_d_mm`, `bore_depth_mm` |
| hub ring round the bore, servo face | 9.28 mm outer diameter, height not measured | `hub_ring_od_mm` |
| small boss, servo face | reading 2.3 mm, height or diameter not confirmed | not modelled |
| keyhole through the floor | 2.55 mm hole, concentric, and a 1.75 mm slot from the centre to the 6.22 mm circle, one side; about 4.4 mm long | `key_hole_d_mm`, `key_slot_w_mm` |
| screw-head recess, flat face | 5.6 mm diameter, 10.15 mm deep | `head_recess_d_mm` |
| pulley height | 15.94 mm | floor = 15.94 - 10.15 - 4.08 = 1.71 mm (`floor_mm`) |
| toothed drum, rim | 24.71 mm, 25.5 mm | reference only; our drum stays |

All in `hardware/servo-mounts.yaml` `mounts.ax12a.shaft_mount` with
`source: measured on the lab's orange pulley, Raman 2026-11-09`, mirrored in the fallback table
of `biogripper/compiler/cad/kit.py`. Not in `hardware/servos.yaml`: every line there cites the
ROBOTIS e-manual (`tests/mjcf/test_calibration.py::test_servo_lines_cite_the_emanual`), and these
numbers come from a lab part. The hole sizes are used as measured: they are the printed
pulley's sizes and that pulley fits. The template's existing offsets (horn screw holes + 0.4 mm,
centre bore over the screw head + 0.5 mm) are clearances over nominal hardware sizes, not
print-shrink offsets, and are not applied to this branch.

## What changed

- `grammar/bricks/spool.yaml`: `mount: {enum: [horn, shaft], default: horn, drawn: false}`. The
  default keeps every existing design and its design_id; derive, the samplers and the per-brick
  archives never draw it (as the vertebra `chain`).
- `SpoolCAD` (`biogripper/compiler/cad/actuator.py`), `mount: shaft` (round pulley, servos with a
  `shaft_mount` entry, today only the AX-12A; anything else raises a ValueError the validator
  reports): no horn screw holes, counterbores or 5.5 mm centre bore. From the servo face: a
  9.28 mm hub ring, the 6.22 x 4.08 mm shaft bore, a 1.71 mm floor with the keyhole (2.55 mm hole
  and the 1.75 mm slot to +X, clipped to the bore circle), and the 5.6 mm head recess from the far
  face down to the floor. Drum radius 11.5 mm, drum width 8 mm, flanges (27 mm) and the 1.2 mm
  tendon hole at the drum's mid-width are the horn spool's.
- The hub ring's height is set by the knot, not measured: the tendon hole runs into the head
  recess, where the knot sits, so the hole's lower edge must clear the screw head on the floor.
  With room for an M2.5 socket head (2.5 mm, `SHAFT_HEAD_H_MM`) and 0.5 mm for the knot
  (`KNOT_ROOM_MM`), the drum stands 3.39 mm higher than on the horn spool: the ring is 3.39 mm
  high. The spool grows from 11.5 to 14.89 mm (the orange pulley is 15.94 mm). The head recess is
  9.10 mm deep. The drum's mid-width is 9.39 mm from the servo face, against 9.0 mm on the
  estimated 3 mm horn before, so the tendon line moves by 0.4 mm along the servo axis.
- Part: one valid closed solid, 27.0 x 27.0 x 14.89 mm, 5,175 mm3 (horn version 4,431 mm3),
  3.2 g in the compiler's PLA mass model (the horn spool 3.1 g; 6.4 g if printed solid).
- Print orientation: far face on the bed (`part_orientations`: `flange_up`, part -Z up), so the
  base flange is not printed hanging over the narrow ring and the floor bridges the 5.6 mm
  recess. The horn spool keeps `axis_vertical`.
- BOM: a row `spool_centre_screw` (qty 1, the servo's centre screw into the shaft; size not
  known).
- `scripts/assembled_render.py`: the drum height comes from `SpoolCAD.dims` (`z_drum`) instead of
  the fixed 2 + 4 mm, and a shaft-mount spool is drawn on the bare shaft with no horn.

## Design

`tests/cad/data/first_finger_v3_13b4990c960c.json`: ac1f4f7a1a4c with `mount: shaft` on the three
spools, provenance parent ac1f4f7a1a4c. The new parameter changes the design_id: 13b4990c960c.
`f0_root`, `f0_chain00` and `f0_return` compile to bit-identical STLs, so the TPU chain and strip
printed from ac1f4f7a1a4c on 2026-11-09 serve 13b4990c960c; only `f0_spool0` differs. The PLA
plate (root and spool) is sliced from `build/first-finger-v3/13b4990c960c/` (finger 0). The
ac1f4f7a1a4c file stays as the record of the TPU print.

## Simulation

The MJCF reads the spool's radius and, with compiled masses, the spool's mass on the hub body.
The radius is unchanged and the MJCF of 13b4990c960c equals that of ac1f4f7a1a4c apart from the
model name; the compiled spool mass rises by 0.04 g (3.14 to 3.18 g) on a fixed body. No MJCF or sim change;
`experiments/calibration/first-finger-v3-sim-curl.md` stays the reference.

## Checks

- `tests/cad/test_spool_shaft_mount.py`: measured numbers in the servo entry; one valid closed
  solid with the bounding box of its parameters; bore, floor, keyhole, recess and ring probed
  0.005 mm either side of each measured surface; tendon hole 3.0 mm over the floor; every
  horn-mount spool (12 cases over XL330, XM430, AX-12A, round and flat) with the volume and box
  of main 75eeeaf (their STLs were also sha256-identical before and after); `mount` not drawn;
  13b4990c960c validates and compiles, with the root and TPU parts byte-identical to
  ac1f4f7a1a4c.
- Renders (scratchpad of the dispatch, not in the repo): the spool alone from the servo side and
  in half section, and the assembled bench finger with the spool on the bare shaft.

## Alternatives

- Make `shaft` the AX-12A's default: keeps the id ac1f4f7a1a4c but gives an existing design_id a
  different spool; rejected (a design_id names one geometry).
- Keep the horn mount and buy an AX-12A horn: possible, but the lab has the shaft and a pulley
  that fits it today; the horn branch stays for that case.
- Copy the orange pulley's 10.15 mm recess and 15.94 mm height: the recess only has to reach the
  floor; the height here follows from the knot and the head.
- Move the tendon hole or the knot (a side slot, a pin): rejected for this change; the drum and
  its tendon hole stay as on the horn spool.
- Hub ring as wide as the flange: rejected; the measured 9.28 mm ring is what the pulley sits on,
  and a wider face could touch the case.

## Open points

- The centre screw: only the 2.55 mm hole and the 5.6 mm recess are known. The head room assumes
  a head up to 2.5 mm high (M2.5 socket head; M2 is 2.0 mm). Raman: the screw's thread, length
  and head height. The screw that holds the orange pulley fits the same 1.71 mm floor.
- The hub ring's height and the 2.3 mm boss on the orange pulley: not modelled. If the shaft
  stands proud of the case by more than 4.08 mm the floor rests on it; if less, the ring's face
  rests on the case or bearing collar, as the orange pulley's does.
- A hole modelled at 6.22 mm prints a little under that; if the shaft does not go in, the bore
  takes the print offset of the calibration fit classes (Task 18) or a reamer.
- The generated assembly step in `biogripper/critics/readiness.py` still says "on the horn"; the
  hand-written guide `hardware/assembly/first-finger-ac1f4f7a1a4c.md` is updated.

## Files

`biogripper/compiler/cad/actuator.py`, `biogripper/compiler/cad/kit.py`, `hardware/servo-mounts.yaml`,
`grammar/bricks/spool.yaml`, `scripts/assembled_render.py`,
`tests/cad/test_spool_shaft_mount.py`, `tests/cad/data/first_finger_v3_13b4990c960c.json`,
`hardware/assembly/first-finger-ac1f4f7a1a4c.md`; notes appended to
`docs/decisions/2026-11-03-vertebra-chain-integrity.md` and
`docs/decisions/2026-11-09-first-finger-tpu-on-p1s.md`.
