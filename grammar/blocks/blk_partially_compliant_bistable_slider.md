---
id: blk_partially_compliant_bistable_slider
name: Partially compliant bistable slider
organism: 'none (engineered bistable mechanism: fixed-pinned compliant links, rigid
  links and a slider)'
structure: Initially straight fixed-pinned compliant links that deflect largely, combined
  with rigid links and a sliding mass; compliant members 3D printed.
function: 'Engineered: a bistable slider that can also be driven under feedback as
  a linear actuator with a dwell at set positions.'
mechanism: Large deflection of the compliant links stores energy and gives two stable
  slider positions; the source models it with elliptic integrals and a pseudo-rigid-body
  model and closes a state-feedback loop on the slider trajectory.
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Mechanism parts including the compliant members 3D printed, process not stated in
  the abstract, 2019
actuation:
- passive
- servo
parameters:
- name: compliant_link_length_mm
  min: 20
  max: 80
  unit: mm
  note: my proposal
- name: link_angle_deg
  min: null
  max: null
  unit: deg
  note: the source analyses the dependence on link angles
- name: slider_stroke_mm
  min: null
  max: null
  unit: mm
  note: not in the abstract
references:
- doi: 10.1115/1.4045151
  arxiv: null
  title: Design, Analysis, Experimentation, and Control of a Partially Compliant Bistable
    Mechanism
  year: 2019
  resolved: true
tags:
- lock
confidence: 0.4
status: verified
restricted: false
notes: Opus escalation card for seed s007, abstract only. A bistable slider could
  latch a tip open or closed under a tendon; relevance moderate. No embedded instructions
  found.
provenance:
  query: PETG printed bistable mechanism
  seed: s007
  source: s2
  worker: opus-escalation
  agent: opus-escalation
  batch: 4
---

# Partially compliant bistable slider

Organism: none (engineered bistable mechanism: fixed-pinned compliant links, rigid links and a slider).

Structure. Initially straight fixed-pinned compliant links that deflect largely, combined with rigid links and a sliding mass; compliant members 3D printed.

Function. Engineered: a bistable slider that can also be driven under feedback as a linear actuator with a dwell at set positions.

Mechanism. Large deflection of the compliant links stores energy and gives two stable slider positions; the source models it with elliptic integrals and a pseudo-rigid-body model and closes a state-feedback loop on the slider trajectory.

Scale: organism 40 to 120 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- Mechanism parts including the compliant members 3D printed, process not stated in the abstract, 2019

References:
- Design, Analysis, Experimentation, and Control of a Partially Compliant Bistable Mechanism (2019), doi:10.1115/1.4045151

Notes. Opus escalation card for seed s007, abstract only. A bistable slider could latch a tip open or closed under a tendon; relevance moderate. No embedded instructions found.
