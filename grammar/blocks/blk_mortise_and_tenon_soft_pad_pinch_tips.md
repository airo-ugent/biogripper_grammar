---
id: blk_mortise_and_tenon_soft_pad_pinch_tips
name: Mortise-and-tenon soft-pad pinch tips
organism: None (flat pinch abstracted from digit tips; source names no biological
  model)
structure: Flat fingertips that join the finger links through mortise-and-tenon interfaces
  and carry a soft pad on the grasping face; the hybrid soft-rigid head is closed
  by a four-bar linkage on a motorized leadscrew.
function: Puts a large, gentle contact area on thin flat objects (surgical instruments)
  so they can be pinched or enveloped, detected by camera, and picked from flat and
  non-flat surfaces.
mechanism: Linear and torsional spring compliance in the fingers gives passive adaptation
  during closure while the four-bar gives repeatable pinch geometry; the soft pad
  raises contact area and friction on low-profile, slippery tools.
bio_scale_mm:
- 60.0
- 110.0
print_scale_mm:
- 10.0
- 30.0
fdm_evidence: []
other_print_evidence:
- Compliant gripper with soft and rigid components fabricated by a hybrid 3D-printing
  approach (process family not stated in the abstract), Kim 2022
actuation:
- servo
- passive
parameters:
- name: maximum instrument mass grasped
  min: 0.60673
  max: 0.60673
  unit: kg
  note: 606.73 g reported
- name: grasping speed
  min: 3.21
  max: 3.21
  unit: mm/s
  note: autonomous grasp trials
- name: grasp time
  min: 15.81
  max: 15.81
  unit: s
  note: mean per object
- name: success rate
  min: 0.67
  max: 0.67
  unit: fraction
  note: 10 of 12 tools
- name: tip interface
  min: null
  max: null
  unit: null
  note: 'mortise-and-tenon: snap-in replaceable flat fingertip, dimensions not reported'
references:
- doi: 10.1007/s11012-022-01594-6
  arxiv: null
  title: 'SurgGrip: a compliant 3D printed gripper for vision-based grasping of surgical
    thin instruments'
  year: 2022
  resolved: true
tags:
- grasp
- conform
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: the soft pad repeats pad_plain / blk_mammalian_fingertip_digital_pulp
  territory, but the mortise-and-tenon is the interesting part for the grammar - a
  printed, removable fingertip interface comparable to the dg2f_tip mount brick; print_scale_mm
  [10, 30] refers to the tip brick itself, bio_scale_mm [60, 110] to the finger head
  scale (neither reported numerically - estimates, flagged). Abstract only; ''compliant
  3D printed'' without process statement, so evidence in other_print_evidence, not
  fdm_evidence.'
provenance:
  query: TPU 95A printed compliant gripper finger
  seed: t025
  source: s2
  worker: t025
  batch: 2
---

# Mortise-and-tenon soft-pad pinch tips

Organism: None (flat pinch abstracted from digit tips; source names no biological model).

Structure. Flat fingertips that join the finger links through mortise-and-tenon interfaces and carry a soft pad on the grasping face; the hybrid soft-rigid head is closed by a four-bar linkage on a motorized leadscrew.

Function. Puts a large, gentle contact area on thin flat objects (surgical instruments) so they can be pinched or enveloped, detected by camera, and picked from flat and non-flat surfaces.

Mechanism. Linear and torsional spring compliance in the fingers gives passive adaptation during closure while the four-bar gives repeatable pinch geometry; the soft pad raises contact area and friction on low-profile, slippery tools.

Scale: organism 60 to 110 mm; proposed brick 10 to 30 mm.

Other print evidence (not FDM):
- Compliant gripper with soft and rigid components fabricated by a hybrid 3D-printing approach (process family not stated in the abstract), Kim 2022

References:
- SurgGrip: a compliant 3D printed gripper for vision-based grasping of surgical thin instruments (2022), doi:10.1007/s11012-022-01594-6

Notes. Overlap: the soft pad repeats pad_plain / blk_mammalian_fingertip_digital_pulp territory, but the mortise-and-tenon is the interesting part for the grammar - a printed, removable fingertip interface comparable to the dg2f_tip mount brick; print_scale_mm [10, 30] refers to the tip brick itself, bio_scale_mm [60, 110] to the finger head scale (neither reported numerically - estimates, flagged). Abstract only; 'compliant 3D printed' without process statement, so evidence in other_print_evidence, not fdm_evidence.
