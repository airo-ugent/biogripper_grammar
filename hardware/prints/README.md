# Print log

One `<job>.yaml` per print job, written by the print workflow (plan Task 13) and checked
with `biogripper ops print-log check <file>` (`biogripper/ops/prints.py`, `PrintLog`).
A part counts as printed only when `status: confirmed_ok` carries a `confirmed_by` human
from `#request` (Raman, Francis or Elias). Job names are `<date>-<letter>`.

```yaml
job: 2026-10-28-a
design_id: 3f9c2a1b7e        # the design the parts belong to
parts: [finger_v0_seg_1, finger_v0_seg_2, finger_v0_tip]
print_class: first_print     # calibration | finger_proof | first_print | trial
printer: h2d
file: plate-pla.gcode.3mf
material: PLA
nozzle: right                # AMS feeds the right nozzle; the external spool the left
approved_by: Raman
approved_at: "2026-10-28T09:12"
snapshots:                   # plate clear, layer >= 3, final
  - state/prints/2026-10-28-a/plate-clear.jpg
  - state/prints/2026-10-28-a/layer-3.jpg
  - state/prints/2026-10-28-a/final.jpg
status: confirmed_ok         # approved | printing | paused | failed | finished | confirmed_ok | rejected
confirmed_by: Raman
removed: true
inspection:
  - {feature: pin hole, nominal_mm: 3.0, measured_mm: 2.9, tool: callipers}
  - {feature: tendon channel, nominal_mm: 1.5, measured_mm: 1.4, tool: callipers}
  - {feature: wall, nominal_mm: 1.2, measured_mm: 1.25, tool: callipers}
defects: []
notes: curls under tendon pull by hand
```

Snapshots live under `state/prints/<job>/` (git-ignored); the log lists their paths.
