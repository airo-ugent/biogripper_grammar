# 2026-10-21: readiness rule `strip_ports`; the spool's port read as the horn interface

Sim-engineer (Opus), orchestrator dispatch of 2026-10-21 (item 2), from "Readiness" in
`docs/decisions/2026-10-21-strip-in-round-channel.md` and the Research Plan follow-up on the
spool's `mech_in` port name. Code: `biogripper/critics/readiness.py`. No brick YAML, template,
validator or compiler change.

## Rule

`strip_ports`, after `channels`: for every `tpu_strip` tendon in `channels.json`
(`strip_tendons`: finger, tendon index, `section_mm` w x t, written by the compiler for strip
routes only), the strip passes a round tendon port of diameter D only if

    sqrt(w^2 + t^2) + 2 x 0.15 mm <= D        (`effective.STRIP_PLAY_MM`, per side)

Ports checked, each named in the failure with its diameter and the required size:

- every segment port of kind `tendon` with a `diameter_mm` in `channels.json` (`f0_seg03 tendon_in`);
- the root's and the tip's channel ports (`f0_root tendon_in`, `f0_root tendon_out`,
  `f0_tip tendon_in`), from their templates' `channel_ports` with the compiler's context
  (`finger_context`, `with_context`, as `assemble.compile_design` emits them; these ports are not
  in `channels.json`);
- the palm's tendon hole under each root (`hub.TENDON_HOLE_MM`, 3.0 mm) when the hub is a `palm`;
- the spool entry: on the flat drum the strip lies flat, so there the width plus the play must
  fit the drum width (`SpoolCAD.dims()["drum_h"]` with the compiler's `spool_context`); a round
  drum under a strip fails. The label names the spool's mounting as `dxl_horn`.

Status: `pass` when every port fits; `fail` with the failing ports; `pending` when the design is
not given (the segment ports are checked, root, tip, palm and spool are not) or a template could
not be read; `pass` with "no tpu_strip tendon" for a cord-only design, so cord designs see no
change. Value: the smallest margin D minus the required size, in mm.

## Spool port as a horn interface

`PORT_INTERFACES = {("spool", "mech_in"): "dxl_horn"}` and `interface_of(brick, port, reg)`:
where the readiness critic reads the spool's input port (the strip rule's spool entry) it reads
the horn interface, not `m3insert`. The YAML (`grammar/bricks/spool.yaml` `mech_in: m3insert`)
and the validator's port names are unchanged; they change with Task 22.

## Servo rule moment arm

`rule_servo` for a spool whose route is a strip: the limit is 0.6 x stall / (r + t / 2), the
moment arm of the MJCF (`docs/decisions/2026-10-21-strip-tendon-mjcf.md`): XL330 at r 10 mm
29.02 N (cord 31.20 N). The detail says "spool r 10 mm + strip t / 2 0.75 mm = 10.75 mm moment
arm (flat drum)".

## Result on a compiled strip design

`tests/fixtures/vertebral_3finger.json` with its routes as 4.5 mm strip channels (strip 3.9 x
1.5 mm, needs 4.48 mm), finger 0 compiled: 22 segment ports of 4.50 mm, the root's two and the
tip's port of 4.50 mm and the flat drum (4.9 mm, needs 4.2 mm) pass; the palm's tendon hole of
f0_root (3.00 mm) fails by 1.48 mm. At 4.0 mm (3.3 x 1.5 mm, needs 3.92 mm) and 5.0 mm
(4.4 x 1.5 mm, needs 4.95 mm) the palm hole fails as well. Every strip design on a `palm` fails
`strip_ports` at the palm until the palm's tendon hole follows the route's channel: a palm
template change (cad-engineer, `compiler/cad/hub.py`), not made here.

## Tests

`tests/critics/test_strip_ports.py` (7): no strip passes and no channels is pending; segment ports
without a design are pending and a 4.0 mm segment port fails named with the required 4.48 mm; the
compiled 4.5 mm strip finger fails only at the palm hole (and `readiness` lists `strip_ports` as
failing); with a 5 mm palm hole it passes through 27 ports with a 0.02 mm smallest margin; an
explicit round drum under a strip fails with the `dxl_horn` label; `interface_of`; the servo
limit at r + t / 2 (29.02 N) against the cord's 31.2 N. `tests/critics/test_readiness.py`
unchanged and passing (cord stand-ins pass `strip_ports`).

## Open

- The palm's 3.0 mm tendon hole (cad-engineer).
- The strain warning at the servo's stall pull (strip decision); the MJCF entry gives the
  stretch per design.
