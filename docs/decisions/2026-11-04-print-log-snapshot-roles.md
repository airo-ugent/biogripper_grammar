# 2026-11-04: print logs must carry the three required snapshots by role

Orchestrator, after the G0 reviewer's read (`docs/decisions/2026-11-04-gate-G0-evidence.md`,
pre-review item 7, found "half done").

## What was wrong

`biogripper/ops/prints.py` enforced the approver on a confirmed print but only *reported* missing
snapshots and inspection through `pending()`. The snapshot check counted paths (three or more), so
three shots of the same layer passed, and a log with none still validated.

## What changes

- The validator now reads each snapshot's role from the file name the bambu workflow writes:
  `plate-clear`, `layer-<n>` with n >= 3, and `final`. A log with status `finished`,
  `confirmed_ok` or `rejected` must hold all three, or it fails to load. A log still `approved` or
  `printing` may hold fewer, since the shots arrive during the print.
- `pending()` no longer reports snapshots (they are now enforced). It still reports a missing
  calliper inspection and a missing design_id.
- A new test loads every committed log under `hardware/prints/`. Both existing logs
  (2026-10-15-a and 2026-10-16-a) pass: their snapshots follow the naming.

## What stays as it was, and why

The calliper inspection is still reported, not required. The confirmed log is written when the
human confirms in `#request`, and the measurements usually follow later (Raman at assembly). Making
the inspection an error would block recording the confirmation itself. Instead the G0 gate and
`/print-queue` read `pending()`: a print with an open inspection is confirmed but not inspected,
and the gate evidence says so (the v2 logs still carry `inspection: []`).

## Files

`biogripper/ops/prints.py` (`snapshot_roles`, `REQUIRED_ROLES`, validator), `tests/ops/test_prints.py`
(role tests, committed-log test).
