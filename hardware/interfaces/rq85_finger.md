# Robotiq 2F-85 finger pad mount (`rq85_finger`)

One printed finger on each 2F-85 jaw, replacing the stock pad; the jaw drives the tendon when
the finger's actuator is `host_jaw`. Template: `biogripper/compiler/cad/mounts.py:Rq85FingerCAD`.

| Feature | Value | Source |
|---|---|---|
| Block | 24 x 24 x 8 mm | our choice |
| Jaw holes | 2 x 3.4 mm, 10 mm apart along X | PLACEHOLDER from plan Task 12, NOT MEASURED |
| Finger side | kit root pattern: 2 M3 insert bores (4.0 mm, 6 mm deep) 10 mm apart along Y | `docs/decisions/2026-10-14-task-12-templates.md` |

FLAG: the 2F-85 pad hole pattern has not been measured. `RQ85_MEASURED = False` in
`mounts.py`; replace `RQ85_HOLE_D_MM`, `RQ85_HOLE_SPACING_MM` and this table from a measurement
entry (calipers on the lab's 2F-85 finger, or the Robotiq 2F-85 instruction manual drawing of the
finger pad), then set the flag.

Measurement entry: none yet.

Verified on hardware: no (2026-10-14).
