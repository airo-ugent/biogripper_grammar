# ISO 9409-1-50-4-M6 mount (`iso50`)

Robots: UR5e (trial arm), FANUC CRX. Template: `biogripper/compiler/cad/mounts.py:Iso50CAD`.

| Feature | Value | Source |
|---|---|---|
| Plate | 63 mm diameter, 8 mm thick, PLA or PETG | plan Task 12 |
| Bolt holes | 4 x 6.6 mm (M6 clearance) on a 50 mm circle at 45, 135, 225, 315 degrees | ISO 9409-1-50-4-M6; Universal Robots UR5e user manual, tool flange drawing |
| Dowel hole | 6 mm at 25 mm radius, 0 degrees | ISO 9409-1-50-4-M6 (6 mm H7 pin on the 50 mm circle) |
| Centring boss | 31.5 mm diameter, 2 mm high, robot side | ISO 9409-1-50 (31.5 mm H7 recess); boss height our choice |
| Cable hole | 10 mm, centre | our choice |
| Gripper side | kit hub pattern: 4 x 3.4 mm on a 42 mm circle at 22.5 + k x 90 degrees, 6.5 x 3.5 mm counterbores on the robot face, screws into the palm or wrist inserts | `docs/decisions/2026-10-14-task-12-templates.md` |

Assembly: screw the mount to the palm (or wrist) first, then the mount to the flange with four
M6 screws and the dowel pin.

Verified on hardware: no (2026-10-14). To check at the first print: boss fit in the UR5e flange
recess, dowel position against the flange's pin hole, M6 screw length.
