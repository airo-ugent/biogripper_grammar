---
id: blk_recoverable_pla_tpu_printed_hooks
name: Recoverable PLA/TPU printed hooks
organism: none; multi-material printed hook teeth of a recoverable mechanical interlock
  (stiff shape-memory PLA skin bonded to a compliant TPU core)
structure: 'Hook-shaped teeth built as a sandwich laminate: a stiff shape-memory PLA
  layer forms and carries the loaded hook, joined to a ductile TPU layer that takes
  the bending. Single-hook and double-hook tooth geometries were compared, the double
  hook putting two teeth side by side so the pull load is shared.'
function: A reusable fastening surface that grips a looped or piled counter-face (terry,
  microfibre, hook-and-loop tape, another hook field) and keeps its load-bearing capacity
  over repeated engage/disengage cycles, because bent-open hooks are reset by a heating
  step instead of staying plastically deformed.
mechanism: 'Programming the hook near PLA''s glass transition gives architecture-dependent
  recovery, while activating near the cold-crystallisation regime gives uniformly
  high shape fixity and recoverability, so the deformed hook returns to its printed
  geometry on reheating. The TPU backing decouples stiffness from ductility: it stores
  and returns the elastic deflection that PLA alone would fail by. The double-hook
  geometry distributed the load, suppressed PLA/TPU interfacial delamination and preserved
  both force and dissipated energy through repeated cycling with thermal recovery,
  where monolithic PLA hooks lost capacity.'
bio_scale_mm:
- 1.0
- 5.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence:
- PLA + TPU sandwich laminates and bio-inspired single-hook and double-hook interlock
  geometries printed by multi-material additive manufacturing ('4D-printed'); the
  abstract names the polymers and multi-material additive manufacturing but never
  says FDM, FFF, fused filament or a filament printer, so it is listed as an unstated
  process, Homssi 2026
actuation:
- passive
- host_jaw
parameters:
- name: hook_height_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: proposed; the abstract reports no hook dimensions. bio_scale_mm [1,5] is this
    proposed printed tooth size, not a measured biological size - the source names
    no organism
- name: hook_pitch_mm
  min: 1.5
  max: 6.0
  unit: mm
  note: proposed spacing between teeth; not in source
- name: hooks_per_interlock_unit
  min: 1
  max: 2
  unit: count
  note: 'from source: single-hook vs double-hook geometry; double preserved force
    and energy under repeated cycling, single fatigued by stress localisation'
- name: pla_skin_mm
  min: 0.4
  max: 1.6
  unit: mm
  note: proportion of the stiff shape-memory layer in the laminate; source describes
    a controlled sandwich architecture without dimensions
- name: tpu_core_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: proportion of the compliant ductile backing; source gives no values
- name: activation_temp_c
  min: null
  max: null
  unit: C
  note: two activation temperatures were characterised (near Tg, and near the cold-crystallisation
    regime); the abstract gives no numeric temperatures
- name: patch_size_mm
  min: 20
  max: 45
  unit: mm
  note: proposed fingertip hook patch on a cobot brick
references:
- doi: 10.1088/1361-665x/ae65ea
  arxiv: null
  title: Thermally recoverable PLA/TPU hooks for durable 4D-printed mechanical interlocks
  year: 2026
  resolved: true
tags:
- adhere
- lock
- capture
confidence: 0.7
status: parked
restricted: false
notes: 'Overlaps pad_microspine (printed hook rows, ''hook'': ''tpu95a|steel_insert'',
  squirrel claw asperity hook lock, sprung hook cassette) in geometry only; the new
  content is recoverability - hooks whose plastic deformation is undone by heat, which
  is the failure mode of every printed hook in that brick. Measured values reported
  by the source are qualitative only (architecture-dependent recovery stability near
  Tg, uniformly high shape fixity and recoverability near cold crystallisation, improved
  cyclic interlocking versus monolithic PLA, double hook suppressed delamination and
  preserved force and energy dissipation); the abstract states no snap/pull-out force
  in N, no energy in J and no cycle count, so nothing numeric could be recorded per
  the brief. FDM evidence deliberately left empty under the batch rule that the process
  must be named (FDM/FFF/fused filament/filament printer) - ''multi-material additive
  manufacturing'' is not that, and the paper must be re-read in full text before this
  card can decide the class. Confidence 0.7: PLA and TPU hooks print easily at 20-45
  mm, but the recovery step needs a heated interface or hot water, which the gripper
  duty cycle may not allow. No snap mechanism from the four already in the library
  is restated here.'
provenance:
  query: printed hooks textile attachment
  seed: h004
  source: s2
  worker: h004
  batch: 4
---

# Recoverable PLA/TPU printed hooks

Organism: none; multi-material printed hook teeth of a recoverable mechanical interlock (stiff shape-memory PLA skin bonded to a compliant TPU core).

Structure. Hook-shaped teeth built as a sandwich laminate: a stiff shape-memory PLA layer forms and carries the loaded hook, joined to a ductile TPU layer that takes the bending. Single-hook and double-hook tooth geometries were compared, the double hook putting two teeth side by side so the pull load is shared.

Function. A reusable fastening surface that grips a looped or piled counter-face (terry, microfibre, hook-and-loop tape, another hook field) and keeps its load-bearing capacity over repeated engage/disengage cycles, because bent-open hooks are reset by a heating step instead of staying plastically deformed.

Mechanism. Programming the hook near PLA's glass transition gives architecture-dependent recovery, while activating near the cold-crystallisation regime gives uniformly high shape fixity and recoverability, so the deformed hook returns to its printed geometry on reheating. The TPU backing decouples stiffness from ductility: it stores and returns the elastic deflection that PLA alone would fail by. The double-hook geometry distributed the load, suppressed PLA/TPU interfacial delamination and preserved both force and dissipated energy through repeated cycling with thermal recovery, where monolithic PLA hooks lost capacity.

Scale: organism 1 to 5 mm; proposed brick 20 to 45 mm.

Other print evidence (not FDM):
- PLA + TPU sandwich laminates and bio-inspired single-hook and double-hook interlock geometries printed by multi-material additive manufacturing ('4D-printed'); the abstract names the polymers and multi-material additive manufacturing but never says FDM, FFF, fused filament or a filament printer, so it is listed as an unstated process, Homssi 2026

References:
- Thermally recoverable PLA/TPU hooks for durable 4D-printed mechanical interlocks (2026), doi:10.1088/1361-665x/ae65ea

Notes. Overlaps pad_microspine (printed hook rows, 'hook': 'tpu95a|steel_insert', squirrel claw asperity hook lock, sprung hook cassette) in geometry only; the new content is recoverability - hooks whose plastic deformation is undone by heat, which is the failure mode of every printed hook in that brick. Measured values reported by the source are qualitative only (architecture-dependent recovery stability near Tg, uniformly high shape fixity and recoverability near cold crystallisation, improved cyclic interlocking versus monolithic PLA, double hook suppressed delamination and preserved force and energy dissipation); the abstract states no snap/pull-out force in N, no energy in J and no cycle count, so nothing numeric could be recorded per the brief. FDM evidence deliberately left empty under the batch rule that the process must be named (FDM/FFF/fused filament/filament printer) - 'multi-material additive manufacturing' is not that, and the paper must be re-read in full text before this card can decide the class. Confidence 0.7: PLA and TPU hooks print easily at 20-45 mm, but the recovery step needs a heated interface or hot water, which the gripper duty cycle may not allow. No snap mechanism from the four already in the library is restated here.
