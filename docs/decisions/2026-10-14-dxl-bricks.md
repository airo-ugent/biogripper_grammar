# 2026-10-14: Dynamixel brick templates `dxl_joint` and `dxl_wrist` (plan Task 12 Step 4b)

Decided by the cad-engineer (Opus) in the Task 12 dispatch; open to change by Francis.

## What and why

Settlement D7 of `docs/decisions/2026-10-14-ops-spec-and-brief-adoption.md`: tendon via a
Dynamixel spool stays the default; two brick families integrate the servo, `dxl_joint` (a
segment with the servo as a direct-drive joint) and `dxl_wrist` (a servo-driven wrist joint),
combinable with tendon chains. No brick-curator promotion entry exists for them: they come from
D7 directly and cite no card (`sources: []`); the curator may add a card (intersegmental
muscle, seahorse tail base) later. Both stay `status: pending_drawing` (the orchestrator's
2026-10-14 dispatch; `tests/grammar/test_bricks.py` pins it) until the servo inventory (Task 26
Step 0, request 3 in `#request`) and the Robotis drawings are in, and the Task 18 coupon (one
joint per servo model) has printed.

Templates: `biogripper/compiler/cad/dxl.py` (`DxlJointCAD`, `DxlWristCAD`); servo data:
`hardware/servos.yaml` (sim-engineer's datasheet file, plus a `cad:` block per model) read by
`kit.servo`, with a datasheet fallback in `kit.py`; interface note: `hardware/interfaces/dxl.md`.
Tests: `tests/cad/test_templates.py` builds both templates for every servo model and both
horn modes and axes, and checks the cable ports, the pitch check and the TPU refusal.

## Servo envelopes and sources

| Model | Body W x H x D, mm | Mass | Horn | Connector | Supply | Source |
|---|---|---|---|---|---|---|
| XL330-M288-T | 20 x 34 x 26 | 18 g | 4 x M2 on 8 mm (plan) | JST EH 3-pin | 5 V (3.7 to 6) | https://emanual.robotis.com/docs/en/dxl/x/xl330-m288/ |
| XC330-M288-T | 20 x 34 x 26 | 23 g | 4 x M2 on 8 mm (plan) | JST EH 3-pin | 5 V (3.7 to 6) | https://emanual.robotis.com/docs/en/dxl/x/xc330-m288/ |
| XM430-W350-T | 28.5 x 46.5 x 34 | 82 g | 4 x M2.5 on 16 mm (plan) | Molex 3-pin | 12 V (10 to 14.8) | https://emanual.robotis.com/docs/en/dxl/x/xm430-w350/ |

Body sizes, masses and supplies are the e-manual specification tables. The horn outer
diameter (12 and 20 mm), the horn's height over the case (3 mm), the horn axis position
(10 and 11.25 mm from the top end of H) and the case screw sizes are ESTIMATES marked as such in
`hardware/servos.yaml`; the drawings are behind the Robotis download login.

## Geometry choices (the plan fixes the envelope, clearance, horn modes, stop, cable channel)

- Pocket clearance 0.3 mm per side (`kit.FIT_CLEARANCE_MM`) until the Task 18 fit classes.
- `dxl_joint`: servo upright in the housing (H along Z, connectors on the dorsal floor, horn near
  the flexion face, D along Y, W along X); walls 1.6 mm; 3.6 mm proximal wall and 3.6 mm fork
  cross plate carry the pin2 holes (2 mm, the lower one above the cable channel); 4.6 mm floor
  holds the 6 x 3 mm cable channel with a slot up to the connectors; the horn opening is a
  U-slot open to the top so the servo drops in; two case screws through the far wall.
  - `horn: axial`: fork of 2.5 mm side plates (horn bolt circle on +Y, 2 mm idler pin in a boss
    on -Y) and the cross plate at the chain's distal end.
  - `horn: offset`: the joint axis on 2 mm pins in bosses on a 6 mm housing extension; crank on
    the horn, coupler link and fork lever at 6 mm radius (parallelogram, joint angle = servo
    angle); layers crank / link / fork 2.5 mm each with 0.3 mm gaps.
  - Stop: a 2.5 mm boss on the -Y wall 6 mm from the joint axis runs in an arc slot of the -Y
    fork plate from 0 to `range_deg`.
  - The fork cross plate must clear the housing corner it sweeps (and the proximal corner past
    90 degrees), so the pitch has a floor per servo and mode: XL330/XC330 axial 33.9 mm
    (35.5 mm past 90 degrees), offset 43.8 mm; XM430 axial 42.3 mm, offset 53.5 mm (above the
    50 mm maximum: not buildable as specified). `pitch_mm` min 20 -> 34 in the YAML;
    `DxlJointCAD.check` reports the rest; below the floor the template builds at the floor.
- `dxl_wrist`: 8 mm base ring with the kit insert pattern, 6 mm output ring with kit clearance
  holes counterbored on its proximal face, rings 50 mm, wrist walls 2.4 mm.
  - `roll`: servo with its horn face distal and the horn on the ring axis; output ring bolted to
    the horn; a 2 mm stop boss on the housing end in an arc slot of the output ring
    (+-`range_deg`/2); the rings grow to pass the cable below the servo (65 mm XL330, 88 mm
    XM430).
  - `flex`: servo lengthwise, connectors on the base ring over its 8 mm cable hole; fork with
    the horn plate and an idler plate whose arms narrow to 8 mm where they meet the output ring,
    between the hub screws; stop boss and arc slot as in the joint (+-`range_deg`/2).
- PETG or PLA only; any other material raises `ValueError`.
- BOM: the compiler adds the servo per `dxl_joint` segment and per `dxl_wrist`
  (`mass_servo_g` in the YAMLs); `dxl_wrist` counts 4 inserts, `dxl_joint` none.

## Open questions for the inventory (Task 26 Step 0)

1. Which models the lab holds (narrows the `servo` enums) and their horns (the XL330 horn bolt
   circle and the XM430 horn hole set).
2. Horn outer diameter, height over the case, and axis position from the top end: replace the
   estimates in `hardware/servos.yaml`.
3. Case screw positions on the XL330/XC330 back face and the XM430 nut slots.
4. Cable lengths of the lab's 3-pin cables, which set how far the `cable_out` port may run.
5. Whether a tendon for a distal chain should pass through `dxl_joint` (its YAML has no tendon
   port today; D7 combines a servo proximal joint with a tendon-driven distal chain whose spool
   would then sit on the joint or in the palm).

## 2026-10-14: `pitch_mm` max 50 -> 55 mm

Opus follow-up dispatch from the orchestrator, on the cad-engineer's finding above (the XM430
with the offset horn needs a 53.5 mm pitch, above the 50 mm maximum, so it was not buildable as
specified). `dxl_joint.pitch_mm` max is now 55 mm, which leaves 1.5 mm over the XM430 offset
floor; the minimum (34 mm) and the default (35 mm) stay. The other three floors (XL330/XC330
axial 33.9 mm and offset 43.8 mm, XM430 axial 42.3 mm) were inside the range already. Test:
`tests/cad/test_templates.py::test_xm430_offset_horn_fits_the_pitch_range`. The floors rest on
the estimated horn data in `hardware/servos.yaml`; the Task 26 Step 0 inventory may move them.
