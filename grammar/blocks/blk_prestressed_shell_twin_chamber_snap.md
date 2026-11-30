---
id: blk_prestressed_shell_twin_chamber_snap
name: Prestressed shell twin-chamber snap actuator
organism: Dionaea muscipula (Venus flytrap), bistable trap lobes (leaf)
structure: Two separated 3D-printed pneumatic chambers bonded either side of one central
  curved prestressed steel shell; the shell carries the bistability, the chambers
  only supply switching pressure.
function: Raises block tip force, load capacity and stiffness over a plain dual-chamber
  actuator and acts faster through a larger bending angle at the same input pressure;
  built into a two-finger gripper that grasps and holds various objects.
mechanism: Inflating one chamber pushes the prestressed shell past its snap threshold,
  after which the shell's stored elastic energy completes the transition; the other
  stable state holds with no pressure. Which chamber is pressurised picks the direction,
  so a low-pressure chamber gets multiplied output.
bio_scale_mm:
- 20.0
- 45.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Two separated actuation chambers, described in the abstract only as 3D-printed,
  process and material not stated, Wang 2020
actuation:
- pneumatic
- passive
parameters:
- name: chamber_count
  min: 2
  max: 2
  unit: count
  note: one separated chamber on each side of the shell
- name: finger_count
  min: 2
  max: 2
  unit: count
  note: two-finger gripper demonstrator
- name: shell
  min: null
  max: null
  unit: null
  note: central prestressed steel shell; thickness, curvature and prestress level
    not in the abstract
- name: snap_trigger_pressure
  min: null
  max: null
  unit: kPa
  note: derived and experimentally validated in the source; value not in the abstract
references:
- doi: 10.1088/1748-3190/aba091
  arxiv: null
  title: A soft pneumatic bistable reinforced actuator bioinspired by Venus Flytrap
    with enhanced grasping capability
  year: 2020
  resolved: true
tags:
- grasp
- lock
- stiffen
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: a different structural route to tip_bistable (rigid prestressed shell
  between soft chambers, not a one-material snapping shell); related in spirit to
  the sea-anemone bistable pin dome family but not a restatement of it. Abstract read
  only. Per the brief the abstract says 3D-printed without naming FDM, FFF, fused
  filament or a filament printer, so the build sits in other_print_evidence and fdm_evidence
  stays empty. No measured force, pressure, time or angle appears in the abstract
  - gains over the dual-chamber actuator are stated qualitatively only - so magnitudes
  are unknown until the PDF is read. Printable hypothesis: the steel shell is the
  one part a brick cannot copy as metal, so substitute a curved PETG or PLA spine
  prestressed between two printed TPU chambers; the 0.5 confidence reflects that substitution
  risk, not the geometry.'
provenance:
  query: Venus flytrap inspired 3D printed gripper
  seed: c029
  source: openalex
  worker: c029
  batch: 4
---

# Prestressed shell twin-chamber snap actuator

Organism: Dionaea muscipula (Venus flytrap), bistable trap lobes (leaf).

Structure. Two separated 3D-printed pneumatic chambers bonded either side of one central curved prestressed steel shell; the shell carries the bistability, the chambers only supply switching pressure.

Function. Raises block tip force, load capacity and stiffness over a plain dual-chamber actuator and acts faster through a larger bending angle at the same input pressure; built into a two-finger gripper that grasps and holds various objects.

Mechanism. Inflating one chamber pushes the prestressed shell past its snap threshold, after which the shell's stored elastic energy completes the transition; the other stable state holds with no pressure. Which chamber is pressurised picks the direction, so a low-pressure chamber gets multiplied output.

Scale: organism 20 to 45 mm; proposed brick 40 to 80 mm.

Other print evidence (not FDM):
- Two separated actuation chambers, described in the abstract only as 3D-printed, process and material not stated, Wang 2020

References:
- A soft pneumatic bistable reinforced actuator bioinspired by Venus Flytrap with enhanced grasping capability (2020), doi:10.1088/1748-3190/aba091

Notes. OVERLAP: a different structural route to tip_bistable (rigid prestressed shell between soft chambers, not a one-material snapping shell); related in spirit to the sea-anemone bistable pin dome family but not a restatement of it. Abstract read only. Per the brief the abstract says 3D-printed without naming FDM, FFF, fused filament or a filament printer, so the build sits in other_print_evidence and fdm_evidence stays empty. No measured force, pressure, time or angle appears in the abstract - gains over the dual-chamber actuator are stated qualitatively only - so magnitudes are unknown until the PDF is read. Printable hypothesis: the steel shell is the one part a brick cannot copy as metal, so substitute a curved PETG or PLA spine prestressed between two printed TPU chambers; the 0.5 confidence reflects that substitution risk, not the geometry.
