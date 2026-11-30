# 2026-11-09: first finger v3 TPU plate printed on the P1S, started by hand

## What

Raman asked in `#general` on 2026-11-09 12:29 CET (thread 1794223785.014919): the H2D has no TPU
loaded, the P1S (single nozzle) has TPU; slice the TPU part, put it on the USB stick in the lab
PC and he starts the print on the P1S by hand.

- Sliced by the orchestrator through the project's slice path (`biogripper slice` with
  `slice.sh`), TPU parts only (`f0_chain00`, `f0_return`) of design ac1f4f7a1a4c, with the
  project's `tpu95a` overrides (`hardware/print-profiles/materials.yaml`: 240 C, 3.2 mm3/s,
  0.15 mm layers, 3 walls, 8 % gyroid, tree supports) on the BBL profiles `Bambu Lab P1S 0.4
  nozzle`, `0.20mm Standard @BBL X1C`, `Generic TPU`, textured PEI plate. Mapping and output:
  `build/first-finger-v3/ac1f4f7a1a4c-p1s/` (`materials-p1s.yaml`, `slice.json`,
  `plate-tpu95a.gcode.3mf`; git-ignored). Plate: 2 parts, 9,395 s (2 h 37 min), 18.33 g;
  extrusion inside X 18 to 240, Y 1.5 to 180 mm of the 256 mm bed. The H2D plate was 2 h 39 min.
- The USB stick (`/dev/sdc1`) was not mounted and the `biobricks` account may not mount it
  (polkit). The file is at `~/models/raman/first-finger-v3-ac1f4f7a1a4c-tpu-p1s.gcode.3mf`
  until Raman mounts the stick or copies it.

## Why this departs from the print rule, and what still holds

CLAUDE.md: printing only through the `bambu` CLI, with camera snapshots by the orchestrator; the
P1S is status only. Here a human starts the print by hand on the P1S, so the orchestrator takes
no plate-clear or layer-3 snapshot and runs no `bambu wait` (the P1S does not answer over the
LAN or the cloud either). Raman is one of the three print approvers, and his request is taken as
the approval of the TPU plate only (print class: first print, approval only). What still holds:
the human confirmation of success, the print-log entry `hardware/prints/<job>.yaml` with the
design_id, the slicer settings above and the printer `p1s` once Raman confirms, and the
inspection of assembly step 3. The PLA plate (root and spool) still waits for Raman's two
calliper checks on the AX-12A horn and prints on whichever printer has PLA.

## Alternatives

- Load TPU on the H2D: the H2D has not answered since 2026-10-20, and Raman chose the P1S.
- Send the file through Slack: rejected; no print files or CAD on Slack.
- Slice with the H2D TPU profile and let the P1S convert: rejected; the P1S needs its own
  machine profile (start G-code, bed size).

## Note 2026-11-09 (cad-engineer)

The PLA plate no longer waits for the horn checks: the lab's AX-12A has no horn, and the spool
now copies the orange pulley's bare-shaft interface
(`docs/decisions/2026-11-09-spool-shaft-mount-ax12a.md`). The PLA plate (root and spool) comes
from design 13b4990c960c, whose root, chain and return strip are byte-identical to those of
ac1f4f7a1a4c, so the TPU plate printed here belongs to both.
