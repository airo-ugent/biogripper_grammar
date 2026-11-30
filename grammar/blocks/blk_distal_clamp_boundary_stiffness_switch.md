---
id: blk_distal_clamp_boundary_stiffness_switch
name: Distal clamp boundary stiffness switch
organism: none (variable-stiffness link of a soft robotic arm; the source names no
  organism)
structure: 'A single printed elastic link - the source''s case is an arm-like soft
  segment in TPU - used in two states: proximal end built in, distal end either left
  free or captured in a rigid constraint. Nothing about the part''s shape, wall or
  material changes between the states.'
function: 'Gives one compliant member two very different load responses: free end
  lets the segment deflect and conform, grounded end lets it brace, push or hold a
  steady contact force without a second actuator along its span.'
mechanism: Bending stiffness of a serial member is set by its support condition as
  much as by its cross-section. The source's modal-frequency study reports 8 Nm/rad
  for the fixed-free constraint of the printed TPU part against 65.6 Nm/rad for the
  fixed-fixed constraint of it, roughly an eightfold step from the boundary alone.
  A tendon-drawn or servo-driven pin, detent or collar that bites the free end and
  grounds it to the palm or the previous link reproduces that switch in a print.
bio_scale_mm:
- 40.0
- 140.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence:
- TPU and ABS link specimens additively manufactured for the variable-stiffness soft
  robotic arm, filament process not stated in the abstract, Şahin 2021
actuation:
- servo
- tendon
- passive
parameters:
- name: link_span
  min: 40
  max: 140
  unit: mm
  note: proposed; the source gives no dimensions
- name: link_wall_thickness
  min: 1.2
  max: 4.0
  unit: mm
  note: proposed; TPU 95A at a 0.4 mm nozzle
- name: constraint_stiffness
  min: 8
  max: 65.6
  unit: Nm/rad
  note: 'from source: fixed-free vs fixed-fixed of the same printed TPU specimen -
    a measured result, not a knob'
- name: clamp_engagement_travel
  min: 2
  max: 8
  unit: mm
  note: proposed; travel the pin or collar needs to reach the link and ground it
- name: clamp_bite_length
  min: 1.5
  max: 6
  unit: mm
  note: proposed; contact length past the neutral axis that decides whether the tip
    is truly grounded in torsion
- name: collar_to_link_clearance
  min: 0
  max: 0.4
  unit: mm
  note: proposed; printed fit that makes the clamp grip rather than slide
references:
- doi: 10.46519/ij3dptdi.961893
  arxiv: null
  title: MODAL FREQUENCY ANALYSES OF THE VARIABLE STIFFNESS MECHANISM DESIGN OF THE
    SOFT ROBOTIC SYSTEM
  year: 2021
  resolved: true
tags:
- stiffen
- lock
- grasp
- scrape
confidence: 0.78
status: verified
restricted: false
notes: 'No organism in the source, so organism is ''none'' plus the device part per
  the batch rule; both scale ranges are proxies for the robotic link since the abstract
  states no dimensions (print envelope chosen so one link can span the 63 mm convex
  pipe and reach an inside corner). No FDM evidence: the abstract names TPU and ABS
  and additive manufacturing but not the process, so it sits in other_print_evidence.
  Overlap: the library has many jamming and preload switches (brick jamming_string,
  blk_beaded_string, blk_particle_fibre_jamming_self_lock, blk_pretensioned_tension_only_spine_chain)
  and anchoring cards (blk_root_anchor_position_programs_hydrostat, blk_peristaltic_dual_anchor_segment_chain),
  but I found no card that changes stiffness by switching the END CONSTRAINT of an
  otherwise unchanged printed link - this looks like a new brick rather than a merge.
  Satisfies promotion criterion 2 (servo or tendon pin, no pneumatics, SMA or EAP).
  Residual doubt: the 8 vs 65.6 Nm/rad pair is that author''s specimen and boundary
  idealisation, not ours; a coupon test on our geometry is needed before a brick parameter
  set is fixed.'
provenance:
  query: stiffness switching mechanism robotic finger
  seed: j032
  source: crossref
  worker: j032
  batch: 3
---

# Distal clamp boundary stiffness switch

Organism: none (variable-stiffness link of a soft robotic arm; the source names no organism).

Structure. A single printed elastic link - the source's case is an arm-like soft segment in TPU - used in two states: proximal end built in, distal end either left free or captured in a rigid constraint. Nothing about the part's shape, wall or material changes between the states.

Function. Gives one compliant member two very different load responses: free end lets the segment deflect and conform, grounded end lets it brace, push or hold a steady contact force without a second actuator along its span.

Mechanism. Bending stiffness of a serial member is set by its support condition as much as by its cross-section. The source's modal-frequency study reports 8 Nm/rad for the fixed-free constraint of the printed TPU part against 65.6 Nm/rad for the fixed-fixed constraint of it, roughly an eightfold step from the boundary alone. A tendon-drawn or servo-driven pin, detent or collar that bites the free end and grounds it to the palm or the previous link reproduces that switch in a print.

Scale: organism 40 to 140 mm; proposed brick 60 to 140 mm.

Other print evidence (not FDM):
- TPU and ABS link specimens additively manufactured for the variable-stiffness soft robotic arm, filament process not stated in the abstract, Şahin 2021

References:
- MODAL FREQUENCY ANALYSES OF THE VARIABLE STIFFNESS MECHANISM DESIGN OF THE SOFT ROBOTIC SYSTEM (2021), doi:10.46519/ij3dptdi.961893

Notes. No organism in the source, so organism is 'none' plus the device part per the batch rule; both scale ranges are proxies for the robotic link since the abstract states no dimensions (print envelope chosen so one link can span the 63 mm convex pipe and reach an inside corner). No FDM evidence: the abstract names TPU and ABS and additive manufacturing but not the process, so it sits in other_print_evidence. Overlap: the library has many jamming and preload switches (brick jamming_string, blk_beaded_string, blk_particle_fibre_jamming_self_lock, blk_pretensioned_tension_only_spine_chain) and anchoring cards (blk_root_anchor_position_programs_hydrostat, blk_peristaltic_dual_anchor_segment_chain), but I found no card that changes stiffness by switching the END CONSTRAINT of an otherwise unchanged printed link - this looks like a new brick rather than a merge. Satisfies promotion criterion 2 (servo or tendon pin, no pneumatics, SMA or EAP). Residual doubt: the 8 vs 65.6 Nm/rad pair is that author's specimen and boundary idealisation, not ours; a coupon test on our geometry is needed before a brick parameter set is fixed.
