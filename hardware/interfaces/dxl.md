# Dynamixel servo interfaces (`dxl_joint`, `dxl_wrist`, `spool`)

Data: `hardware/servos.yaml` (datasheet values from the sim-engineer, plus the `cad:` block the
templates read through `biogripper/compiler/cad/kit.py:servo`). Decision:
`docs/decisions/2026-10-14-dxl-bricks.md`.

| Model | Envelope W x H x D, mm (horn axis along D) | Mass | Horn pattern | Connector | Supply |
|---|---|---|---|---|---|
| XL330-M288-T | 20 x 34 x 26 | 18 g | 4 x M2 on an 8 mm circle | JST EH 3-pin (TTL), two on the bottom end | 5 V nominal, 3.7 to 6 V |
| XC330-M288-T | 20 x 34 x 26 | 23 g | 4 x M2 on an 8 mm circle | JST EH 3-pin (TTL), two on the bottom end | 5 V nominal, 3.7 to 6 V |
| XM430-W350-T | 28.5 x 46.5 x 34 | 82 g | 4 x M2.5 on a 16 mm circle | Molex 3-pin (TTL); the -R variant 4-pin RS-485 | 12 V nominal, 10 to 14.8 V |

Sources: the Robotis e-manual pages
https://emanual.robotis.com/docs/en/dxl/x/xl330-m288/,
https://emanual.robotis.com/docs/en/dxl/x/xc330-m288/,
https://emanual.robotis.com/docs/en/dxl/x/xm430-w350/ (specifications; drawings behind the
download link). The horn patterns are the plan's (Task 12) and are to be checked on the drawings.
ESTIMATES, to replace at the inventory: horn outer diameter 12 / 20 mm, horn 3 mm over the
case, horn axis 10 / 11.25 mm from the top end, case screws M2 / M2.5.

Printed interfaces:
- Pocket clearance 0.3 mm per side until the Task 18 fit classes.
- Cable: 6 x 3 mm channel (`cable_in` / `cable_out`, port type `dxl3`) on the dorsal side of
  `dxl_joint`; 8 mm holes through both rings of `dxl_wrist`.
- `dxl_joint` chains with the tendon families through pin2 faces (2 mm pins); `dxl_wrist`
  carries the kit hub pattern on both rings (inserts on the mount side, counterbored clearance
  holes on the hub side).
- `spool` bolts to the horn with the horn screws; no inserts.
- Never TPU for these parts (PETG or PLA).

Verified on hardware: no (2026-10-14). The servo inventory (request 3 in `#request`) is pending.
