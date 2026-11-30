# TESOLLO DG-2F fingertip mount (`dg2f_tip`)

Template: `biogripper/compiler/cad/mounts.py:Dg2fTipCAD`, which raises
`NotImplementedError("pending Tesollo drawing")`; the compiler lists the brick as missing and
the YAML status `pending_drawing` keeps it out of derivation.

| Feature | Value | Source |
|---|---|---|
| Fingertip interface | unknown | Tesollo drawing requested; status of the request: pending, no drawing in the repo on 2026-10-14 |
| Finger side | kit root pattern (2 M3 inserts 10 mm apart), as `rq85_finger` | `docs/decisions/2026-10-14-task-12-templates.md` |

When the drawing arrives: add the hole pattern here with its source, implement the template on
the `Rq85FingerCAD` pattern, set the YAML status to `template` with a decision entry.

Verified on hardware: no (2026-10-14).
