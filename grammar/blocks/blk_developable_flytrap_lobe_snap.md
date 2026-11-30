---
id: blk_developable_flytrap_lobe_snap
name: Developable flytrap lobe snap
organism: Dionaea muscipula (Venus flytrap), bi-lobed leaf and trigger bristles
structure: Two curved lobes on a hinge, each a developable shell whose two principal
  curvatures are not independent. The flytrap's bristles interlock across the closed
  lobes; in the robotic versions the lobes are asymmetric laminated or origami panels
  with an added bristle lock layer.
function: The trap stores elastic energy by growing the midrib faster than the lobes
  and releases it in a fraction of a second to envelop prey; interlocking bristles
  keep it shut against struggling prey.
mechanism: 'Lobe bistability is itself the actuator: past snap-through the shell jumps
  to the second stable curvature and the closing runs itself. Because the surface
  is developable, bending the straight edge orthogonal to the curve forces curvature
  change to propagate over the whole surface, so one local bend morphs the entire
  lobe; shape-memory-alloy wires drive that one-way and a dielectric-elastomer bristle
  array damps vibration after the switch.'
bio_scale_mm:
- 10.0
- 35.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- sma
- other
- passive
parameters:
- name: closing_time_ms
  min: 0
  max: 100
  unit: ms
  note: curvature change reached within 100 ms while closing - measured snap time
- name: curvature_change_per_m
  min: 18
  max: 18
  unit: 1/m
  note: measured total curvature change of the artificial lobe
- name: capture_time_ms
  min: 0
  max: 300
  unit: ms
  note: origami flytrap gripper achieves effective capture in about 300 ms
- name: lobe_width_mm
  min: 40
  max: 90
  unit: mm
  note: printable proposal for a fingertip pair; biological lobe size not reported
- name: laminate_thickness_mm
  min: null
  max: null
  unit: mm
  note: sets both stable curvatures; not in the abstract
- name: bristle_lock_depth_mm
  min: null
  max: null
  unit: mm
  note: interlock depth not reported
references:
- doi: 10.1088/1748-3182/9/3/036004
  arxiv: null
  title: Flytrap-inspired robot using structurally integrated actuation based on bistability
    and a developable surface
  year: 2014
  resolved: true
- doi: 10.1002/aisy.202200468
  arxiv: null
  title: A Flytrap-Inspired Bistable Origami-Based Gripper for Rapid Active Debris
    Removal
  year: 2023
  resolved: true
- doi: 10.1002/adma.202110384
  arxiv: null
  title: 'Bistable and Multistable Actuators for Soft Robots: Structures, Materials,
    and Functionalities'
  year: 2022
  resolved: true
tags:
- capture
- grasp
- lock
- wrap
confidence: 0.7
status: verified
restricted: false
notes: 'This restates tip_bistable (flytrap snap) and is carded anyway because these
  two sources add measured snap TIMES (100 ms closing with 18 per metre curvature
  change; about 300 ms capture) which tip_bistable carries no time for, plus the developable
  constraint as a design rule for a printed curved strip: do not give a printed lobe
  two independent curvatures. Adds no printed evidence - neither source names a print
  process (2014 uses carbon-fibre prepreg laminate; 2023 unstated) - and the library
  already holds blk_flytrap_lobe_fdm_printed_in_tpe. The bristle half overlaps pad_bristle
  and the latch overlaps pad_microspine, so I did not card the bristle array separately.
  Doubt: the 2023 device is for space-debris capture, whose lock duty is vibration
  damping rather than surface cleaning. bio_scale_mm [10,35] is my estimate of a flytrap
  lobe. Not the brief''s push-triggered bistable helical origami coil, which is a
  helix. No embedded instructions.'
provenance:
  query: bistable tape spring gripper
  seed: s011
  source: openalex
  worker: s011
  batch: 4
---

# Developable flytrap lobe snap

Organism: Dionaea muscipula (Venus flytrap), bi-lobed leaf and trigger bristles.

Structure. Two curved lobes on a hinge, each a developable shell whose two principal curvatures are not independent. The flytrap's bristles interlock across the closed lobes; in the robotic versions the lobes are asymmetric laminated or origami panels with an added bristle lock layer.

Function. The trap stores elastic energy by growing the midrib faster than the lobes and releases it in a fraction of a second to envelop prey; interlocking bristles keep it shut against struggling prey.

Mechanism. Lobe bistability is itself the actuator: past snap-through the shell jumps to the second stable curvature and the closing runs itself. Because the surface is developable, bending the straight edge orthogonal to the curve forces curvature change to propagate over the whole surface, so one local bend morphs the entire lobe; shape-memory-alloy wires drive that one-way and a dielectric-elastomer bristle array damps vibration after the switch.

Scale: organism 10 to 35 mm; proposed brick 40 to 90 mm.

References:
- Flytrap-inspired robot using structurally integrated actuation based on bistability and a developable surface (2014), doi:10.1088/1748-3182/9/3/036004
- A Flytrap-Inspired Bistable Origami-Based Gripper for Rapid Active Debris Removal (2023), doi:10.1002/aisy.202200468
- Bistable and Multistable Actuators for Soft Robots: Structures, Materials, and Functionalities (2022), doi:10.1002/adma.202110384

Notes. This restates tip_bistable (flytrap snap) and is carded anyway because these two sources add measured snap TIMES (100 ms closing with 18 per metre curvature change; about 300 ms capture) which tip_bistable carries no time for, plus the developable constraint as a design rule for a printed curved strip: do not give a printed lobe two independent curvatures. Adds no printed evidence - neither source names a print process (2014 uses carbon-fibre prepreg laminate; 2023 unstated) - and the library already holds blk_flytrap_lobe_fdm_printed_in_tpe. The bristle half overlaps pad_bristle and the latch overlaps pad_microspine, so I did not card the bristle array separately. Doubt: the 2023 device is for space-debris capture, whose lock duty is vibration damping rather than surface cleaning. bio_scale_mm [10,35] is my estimate of a flytrap lobe. Not the brief's push-triggered bistable helical origami coil, which is a helix. No embedded instructions.
