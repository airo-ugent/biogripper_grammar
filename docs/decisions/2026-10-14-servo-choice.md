# 2026-10-14: Dynamixel XL330 series as the default servo

Decision (Francis wyffels, relayed by Raman Talwar in `#request`, 2026-10-14, request 3): the
project restricts itself to the DYNAMIXEL XL330 series for the tendon spools (`spool` brick)
and for the Dynamixel bricks `dxl_joint` and `dxl_wrist`. Another servo from the Dynamixel
line, including models outside the XL range, may be used when the brick's decision entry
gives a written argument (load, speed, size or mass).

Consequences:
- `hardware/servos.yaml` keeps the XL330-M288-T as the default model; the XC330 and XM430
  entries stay as the documented alternatives. Variant (M288 against M077) and the count on
  hand are still being asked (request 3 thread).
- The readiness critic's servo margin and the `dxl_*` templates use the XL330 numbers unless
  a design names another model.
- Open argument for the pre-registration: in the Task 14b wrist bench every tendon-driven
  wrist sags under the D5 wrist load with an XL330 on a 10 mm spool (0.47 N m available
  against 0.96 N m needed). Options: XM430 for the wrist only, a larger spool, or a lighter
  wrist load; to be settled at `prereg-v1` (Task 23).

Recorded by the orchestrator (Claude Fable 5.1).

Addendum (Raman Talwar, 2026-10-14, same thread): the variant and the count on hand do not
matter; servos are ordered when a good morphology needs them, and the lab's GELLO arms supply
XL330s for the first builds. The XL330-M288-T numbers stay as the default in
`hardware/servos.yaml`; the inventory is not a constraint on the search.
