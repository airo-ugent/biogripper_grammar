---
id: blk_six_arm_star_layout_with_peel_release
name: Six-arm star layout with peel release
organism: 'Gekkonidae (geckos), toe pad engagement plus digit curl for peel-off detachment;
  the star arrangement of arms is engineered - device part: multi-arm adhesive end
  effector'
structure: Six soft bending arms radiating in a star from a common centre, each carrying
  a dry-adhesive patch on the face that meets the object, oriented so that the arms'
  powered stroke bends upward, away from the object and against gravity.
function: The gripper is laid on a flat object and carries it with the arms unpowered,
  then spends energy only when it must let go - the inverse of a suction cup or an
  active soft gripper that has to be pressurised to keep holding.
mechanism: In the relaxed state the arms lay the patches onto the surface and the
  directional adhesive holds, so the grip force is sustained by the material, not
  by the supply. Pressurising an arm curls it away from the object, which starts a
  peel at the patch and collapses the holding stress locally instead of pulling the
  patch straight off. The source states that this working principle limits the gripper
  to flat objects or objects with at least one flat surface.
bio_scale_mm:
- 5.0
- 25.0
print_scale_mm:
- 80.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- pneumatic
parameters:
- name: arm_count
  min: 6
  max: 6
  unit: count
  note: 'source-reported: six actuators in a star; a template could span 3-8 but only
    6 is evidenced'
- name: hold_phase_supply_pressure_mpa
  min: 0.0
  max: 0.0
  unit: MPa
  note: 'the source''s point: holding needs no continuous pressurisation, so the hold-state
    demand is zero and only release is powered'
- name: star_diameter_mm
  min: 80.0
  max: 150.0
  unit: mm
  note: my proposal, at the top of the 150 mm build envelope; the source gives no
    dimensions
- name: arm_release_bend_curvature_per_mm
  min: null
  max: null
  unit: 1/mm
  note: not reported; must be enough to lift the arm tip off the patch so a peel front
    runs rather than a normal pull-off
- name: arm_length_mm
  min: null
  max: null
  unit: mm
  note: not reported in the abstract
references:
- doi: 10.3390/biomimetics5020012
  arxiv: null
  title: A Gecko-Inspired Soft Passive Gripper
  year: 2020
  resolved: true
tags:
- adhere
- grasp
- capture
- conform
confidence: 0.35
status: verified
restricted: false
notes: 'Overlap: the same peel-release idea already exists as blk_tendon_loaded_adhesive_tiles_with_peel
  (tendon-loaded) and blk_gecko_toe_pad_self_peeling_release; merge candidate. What
  this reference adds is an energy account - adhesion holds, actuation only peels
  - and an explicit task limit (needs a flat face), which matters for our targets:
  a concave bowl or a 63 mm convex pipe has no flat facet, so an adhesive tip of this
  kind suits only the flat-tile wipe and the petri-dish or sheet pick. As published
  the arms are fluidic (pneumatic), which fails promotion criterion 2; the peel geometry
  is what transfers to a tendon- or servo-driven TPU finger, and confidence 0.35 is
  for that printed carrier geometry, not for the source device. NO FDM EVIDENCE -
  the abstract names no printing, so class (b) will park this card. bio_scale_mm is
  my estimate for a gecko digital pad (not source-reported); print_scale_mm is my
  proposal for the whole star carrier within the 150 mm envelope. No embedded instructions
  in the tool output.'
provenance:
  query: gecko-inspired adhesive gripper
  seed: g028
  source: crossref
  worker: g028
  batch: 3
---

# Six-arm star layout with peel release

Organism: Gekkonidae (geckos), toe pad engagement plus digit curl for peel-off detachment; the star arrangement of arms is engineered - device part: multi-arm adhesive end effector.

Structure. Six soft bending arms radiating in a star from a common centre, each carrying a dry-adhesive patch on the face that meets the object, oriented so that the arms' powered stroke bends upward, away from the object and against gravity.

Function. The gripper is laid on a flat object and carries it with the arms unpowered, then spends energy only when it must let go - the inverse of a suction cup or an active soft gripper that has to be pressurised to keep holding.

Mechanism. In the relaxed state the arms lay the patches onto the surface and the directional adhesive holds, so the grip force is sustained by the material, not by the supply. Pressurising an arm curls it away from the object, which starts a peel at the patch and collapses the holding stress locally instead of pulling the patch straight off. The source states that this working principle limits the gripper to flat objects or objects with at least one flat surface.

Scale: organism 5 to 25 mm; proposed brick 80 to 150 mm.

References:
- A Gecko-Inspired Soft Passive Gripper (2020), doi:10.3390/biomimetics5020012

Notes. Overlap: the same peel-release idea already exists as blk_tendon_loaded_adhesive_tiles_with_peel (tendon-loaded) and blk_gecko_toe_pad_self_peeling_release; merge candidate. What this reference adds is an energy account - adhesion holds, actuation only peels - and an explicit task limit (needs a flat face), which matters for our targets: a concave bowl or a 63 mm convex pipe has no flat facet, so an adhesive tip of this kind suits only the flat-tile wipe and the petri-dish or sheet pick. As published the arms are fluidic (pneumatic), which fails promotion criterion 2; the peel geometry is what transfers to a tendon- or servo-driven TPU finger, and confidence 0.35 is for that printed carrier geometry, not for the source device. NO FDM EVIDENCE - the abstract names no printing, so class (b) will park this card. bio_scale_mm is my estimate for a gecko digital pad (not source-reported); print_scale_mm is my proposal for the whole star carrier within the 150 mm envelope. No embedded instructions in the tool output.
