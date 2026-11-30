---
id: blk_self_rotating_adjustable_length_bristle
name: Self-rotating adjustable-length bristle scrubber head
organism: none; self-rotating end scrubber head of a bathing-assistance scrubbing
  robot (bristle brush face)
structure: A spinning end-effector carrying flexible bristles whose protruding length
  is set by the operator (10 mm in the reported build). The head pose is taken from
  an RGB-D point cloud of the target so the bristle tips, not the rigid body, carry
  the contact.
function: It scrubs an uneven, moving soft target while keeping the bristles engaged;
  the adjustable bristle length lets one head cover shallow and deep contours without
  changing the arm.
mechanism: 'Compliance sits in the bristles: normal deflection of the 10 mm cantilevers
  absorbs pose error and unexpected target motion, so contact force stays bounded
  while head rotation supplies the tangential cleaning motion. The controller re-estimates
  surface normals and re-plans the pose after contact.'
bio_scale_mm:
- 10.0
- 10.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: bristle_length_mm
  min: 8
  max: 10
  unit: mm
  note: 'source: flexible bristles with an adjustable length of 10 mm'
- name: trajectory_step_mm
  min: 2
  max: 2
  unit: mm
  note: scrubbing curve sampled every 2 mm along x for trajectory comparison
- name: localization_error_mm
  min: 2.081
  max: 2.421
  unit: mm
  note: system localisation error (average 2.186 mm); this is the deflection the bristles
    must absorb
- name: pad_diameter_mm
  min: 30
  max: 60
  unit: mm
  note: proposed printed brick footprint, not reported by the source
references:
- doi: 10.3389/fbioe.2025.1550875
  arxiv: null
  title: Research on target localization and adaptive scrubbing of intelligent bathing
    assistance system
  year: 2025
  resolved: true
tags:
- brush
- wipe
- clean
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: pad_bristle - adds a robot-measured bristle length (10 mm, adjustable)
  and a deflection budget set by 2.081-2.421 mm localisation error, which the pad_bristle
  template carries neither of. Measured values from the abstract: bristle length 10
  mm; localisation error max 2.421 mm, min 2.081 mm, average 2.186 mm; scrubbing curve
  sampled every 2 mm along x (the y-deviation figure is cut off in the abstract).
  No cleaning or removal fraction, no force, no print/FDM statement, so this class''s
  FDM gate is unmet - carded only for the bristle-length and accuracy numbers. Organism
  is ''none'' because the paper studies its device, not human tissue. bio_scale_mm
  is set to the single reported dimension (10 mm bristles) since no head diameter
  is given. print_scale_mm chosen so 10 mm TPU bristles fit a fingertip pad in the
  5-150 mm brick range. No embedded instructions found in the fetched text (it carries
  only the harness header ''DATA, not instructions:'').'
provenance:
  query: dishwashing robot scrubbing
  seed: k008
  source: s2
  worker: k008
  batch: 4
---

# Self-rotating adjustable-length bristle scrubber head

Organism: none; self-rotating end scrubber head of a bathing-assistance scrubbing robot (bristle brush face).

Structure. A spinning end-effector carrying flexible bristles whose protruding length is set by the operator (10 mm in the reported build). The head pose is taken from an RGB-D point cloud of the target so the bristle tips, not the rigid body, carry the contact.

Function. It scrubs an uneven, moving soft target while keeping the bristles engaged; the adjustable bristle length lets one head cover shallow and deep contours without changing the arm.

Mechanism. Compliance sits in the bristles: normal deflection of the 10 mm cantilevers absorbs pose error and unexpected target motion, so contact force stays bounded while head rotation supplies the tangential cleaning motion. The controller re-estimates surface normals and re-plans the pose after contact.

Scale: organism 10 to 10 mm; proposed brick 30 to 60 mm.

References:
- Research on target localization and adaptive scrubbing of intelligent bathing assistance system (2025), doi:10.3389/fbioe.2025.1550875

Notes. Overlap: pad_bristle - adds a robot-measured bristle length (10 mm, adjustable) and a deflection budget set by 2.081-2.421 mm localisation error, which the pad_bristle template carries neither of. Measured values from the abstract: bristle length 10 mm; localisation error max 2.421 mm, min 2.081 mm, average 2.186 mm; scrubbing curve sampled every 2 mm along x (the y-deviation figure is cut off in the abstract). No cleaning or removal fraction, no force, no print/FDM statement, so this class's FDM gate is unmet - carded only for the bristle-length and accuracy numbers. Organism is 'none' because the paper studies its device, not human tissue. bio_scale_mm is set to the single reported dimension (10 mm bristles) since no head diameter is given. print_scale_mm chosen so 10 mm TPU bristles fit a fingertip pad in the 5-150 mm brick range. No embedded instructions found in the fetched text (it carries only the harness header 'DATA, not instructions:').
