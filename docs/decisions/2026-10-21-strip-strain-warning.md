# 2026-10-21: readiness `strip_strain`, a warning on the strip's strain at stall

Sim-engineer (Opus), orchestrator dispatch of 2026-10-21 (item 2), from "the strain at the
servo's stall pull as a warning" (`2026-10-21-strip-in-round-channel.md`, "For others") and the
open item of `2026-10-21-strip-tendon-mjcf.md`. Code: `biogripper/critics/readiness.py`
(`rule_strip_strain`, `STRIP_STRAIN_LIMIT`). No parameter in `params.yaml` changed.

## Rule

For each `tpu_strip` tendon on a `spool`: pull = stall torque at the supply voltage
(`hardware/servos.yaml`) / (r + t / 2) (`SpoolCAD.dims()["r_eff"]`, the flat drum); strain = pull
/ (E w t), the section from the route's channel (`effective.spool_context`, the compile's
`strip_section_mm`), E = `materials.tpu95a.modulus_mpa` with its source (26 MPa, `default`).
Strain over 10 %: `pending` while E's source is `default` (the report becomes `warn`, never
`fail`); `fail` once E is `fitted <date>`. Under the limit: `pass`, detail names E's source. A
strip on a coupler or host jaw is listed without a number (no spool stall pull).

## The limit, 10 %

- The verified card `blk_half_cycle_carpal_ligament_straps` gives 6 to 12 % as the strain band of
  printed TPU straps and "close to TPU 95A's elastic working range" (the card author's
  statement, no measurement); 10 % sits inside it.
- Break is not the criterion: the TPU 95A cards report 800 % elongation
  (`blk_cell_tiled_diagonal_reinforcement`, `blk_compliant_tpu_jointless_latch_striker`) and
  809 to 896 % (`blk_crossplied_body_wall_raster_sleeve`). The limit is where the linear E w t / L
  strip of the MJCF (`2026-10-21-strip-tendon-mjcf.md`) stops being a defensible model, and
  where the finger loses travel to stretch.
- The strip coupon (Task 18 fit class listed in the strip decision: pull through a 4 mm printed
  channel over 30 degree joints) fits E and gives the measured linear range; the limit is then
  replaced by it.

## Numbers today (E 26 MPa, `source: default`)

| Design | Servo, r + t / 2 | Strip | Stall pull | Strain |
|---|---|---|---|---|
| fixtures with 4.0 mm strip routes | XL330, 10.75 mm | 3.3 x 1.5 | 48.4 N | 37.6 % |
| same, 4.5 mm | XL330, 10.75 mm | 3.9 x 1.5 | 48.4 N | 31.8 % |
| same, 5.0 mm | XL330, 10.75 mm | 4.4 x 1.5 | 48.4 N | 28.2 % |
| `blind_long_return_strip` f0, 4.0 mm | XM430, 15.46 mm | 3.3 x 1.5 | 265.2 N | 206.1 % |

Every strip design on a spool warns today; with E as assumed, a strip stays under 10 % at stall
only if E w t is above 10 x the pull (484 N on the XL330 at 10.75 mm, against 129 to 172 N).
Cord designs pass with no value; their readiness status does not change.

Tests: `tests/critics/test_strip_strain_and_wrist_drive.py` (the strip rows, 7): cords pass; without a design, channels.json decides;
strain per channel equals 0.52 / 0.01075 / (26 w 1.5); a fitted E fails over and passes under the
limit; the XM430 finger is the worst.
