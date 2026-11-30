---
id: blk_monolithic_compliant_jointed_soft_finger
name: Monolithic compliant-jointed soft finger
organism: 'Homo sapiens (human hand: continuous soft envelope over a rigid endoskeleton)'
structure: The human hand is a hybrid, a rigid skeletal frame sheathed in one continuous
  soft covering with the joints being thickened soft regions rather than separate
  parts. Carrozza's prosthesis copies that by moulding palm and all five fingers as
  a single soft polymer part whose joints are formed in the same piece and whose tendons
  are embedded inside it.
function: For the animal the compliant envelope transmits tendon force while the surface
  conforms to whatever is held, with no hard articulation exposed. For the prosthesis
  it makes a light, cosmetic, safe-in-contact hand whose fingers wrap the object passively
  and which has almost no parts to assemble or wear out.
mechanism: A single motor pulls tendons laid into the mould before it closed; the
  elastomer joint regions bend where they are thin and store that bending energy,
  so the fingers flex in a fixed synergy and re-extend when the tendon relaxes. Adaptivity
  comes from the soft joint deflecting against the object instead of from a controller,
  and the measured cylindrical grasping force was 30 N for the whole one-DoF hand.
bio_scale_mm:
- 70.0
- 95.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence:
- Palm and five fingers moulded as a single soft polymeric part with compliant joints
  and an embedded tendon-driven underactuated mechanism (polymer grade and mould not
  stated in the abstracts), Carrozza 2005 IROS and 2006 ICRA
- Hybrid hand of soft robotic joints over a rigid endoskeleton with three tactile
  sensing layers inspired by skin mechanoreceptors (build process not stated in the
  abstract), Sankar 2025
actuation:
- tendon
- passive
parameters:
- name: fingers in the monolithic body
  min: 1
  max: 5
  unit: count
  note: Carrozza moulded palm plus five fingers; a printed brick could carry one finger
    plus its palm strip
- name: actuated DoF of the whole body
  min: 1
  max: 1
  unit: count
  note: single embedded tendon drive
- name: cylindrical grasping force
  min: 30
  max: 30
  unit: N
  note: measured on the Carrozza 2005 release
- name: finger length
  min: 70
  max: 95
  unit: mm
  note: anthropomorphic finger span used by the prosthetic builds
- name: compliant joint region wall thickness
  min: null
  max: null
  unit: mm
  note: not reported; the design variable that sets hinge deflection and return force
- name: embedded tendon channel diameter
  min: null
  max: null
  unit: mm
  note: not reported; for an FDM route print the channel around the cord or as a closed
    tunnel and ream it
references:
- doi: 10.1109/iros.2005.1545585
  arxiv: null
  title: 'On the development of a novel adaptive prosthetic hand with compliant joints:
    experimental platform and EMG control'
  year: 2005
  resolved: true
- doi: 10.1109/robot.2005.1570515
  arxiv: null
  title: 'A Cosmetic Prosthetic Hand with Tendon Driven Under-Actuated Mechanism and
    Compliant Joints: Ongoing Research and Preliminary Results'
  year: 2006
  resolved: true
- doi: 10.1126/sciadv.adr9300
  arxiv: null
  title: A natural biomimetic prosthetic hand with neuromorphic tactile sensing for
    precise and compliant grasping
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.65
status: verified
restricted: false
notes: 'Overlap: variant of flexure (monolithic flexure hinge, registry gap with no
  source card) extended to a whole single-part hand, and the soft-over-rigid construction
  argument for pad_plain and palm; a merge onto flexure may be the curator''s call.
  Print scale: one finger plus a palm strip, 60 to 110 mm, because a full monolithic
  hand exceeds the 150 mm print band and our grippers need finger-scale bricks. Evidence
  is abstract-level for all three sources here and none states FDM; the moulded route
  is casting, which belongs in other_print_evidence. Sankar 2025 is cited only for
  the hybrid soft-joints-plus-endoskeleton argument, its tactile layers being out
  of mechanical scope. The duplicate 2005 DukeSpace record of the same Carrozza work
  carries no DOI and no arXiv id, so the schema cannot cite it.'
provenance:
  query: adaptive prosthetic hand compliant fingers
  seed: s202
  source: openalex
  worker: s202
  batch: 1
---

# Monolithic compliant-jointed soft finger

Organism: Homo sapiens (human hand: continuous soft envelope over a rigid endoskeleton).

Structure. The human hand is a hybrid, a rigid skeletal frame sheathed in one continuous soft covering with the joints being thickened soft regions rather than separate parts. Carrozza's prosthesis copies that by moulding palm and all five fingers as a single soft polymer part whose joints are formed in the same piece and whose tendons are embedded inside it.

Function. For the animal the compliant envelope transmits tendon force while the surface conforms to whatever is held, with no hard articulation exposed. For the prosthesis it makes a light, cosmetic, safe-in-contact hand whose fingers wrap the object passively and which has almost no parts to assemble or wear out.

Mechanism. A single motor pulls tendons laid into the mould before it closed; the elastomer joint regions bend where they are thin and store that bending energy, so the fingers flex in a fixed synergy and re-extend when the tendon relaxes. Adaptivity comes from the soft joint deflecting against the object instead of from a controller, and the measured cylindrical grasping force was 30 N for the whole one-DoF hand.

Scale: organism 70 to 95 mm; proposed brick 60 to 110 mm.

Other print evidence (not FDM):
- Palm and five fingers moulded as a single soft polymeric part with compliant joints and an embedded tendon-driven underactuated mechanism (polymer grade and mould not stated in the abstracts), Carrozza 2005 IROS and 2006 ICRA
- Hybrid hand of soft robotic joints over a rigid endoskeleton with three tactile sensing layers inspired by skin mechanoreceptors (build process not stated in the abstract), Sankar 2025

References:
- On the development of a novel adaptive prosthetic hand with compliant joints: experimental platform and EMG control (2005), doi:10.1109/iros.2005.1545585
- A Cosmetic Prosthetic Hand with Tendon Driven Under-Actuated Mechanism and Compliant Joints: Ongoing Research and Preliminary Results (2006), doi:10.1109/robot.2005.1570515
- A natural biomimetic prosthetic hand with neuromorphic tactile sensing for precise and compliant grasping (2025), doi:10.1126/sciadv.adr9300

Notes. Overlap: variant of flexure (monolithic flexure hinge, registry gap with no source card) extended to a whole single-part hand, and the soft-over-rigid construction argument for pad_plain and palm; a merge onto flexure may be the curator's call. Print scale: one finger plus a palm strip, 60 to 110 mm, because a full monolithic hand exceeds the 150 mm print band and our grippers need finger-scale bricks. Evidence is abstract-level for all three sources here and none states FDM; the moulded route is casting, which belongs in other_print_evidence. Sankar 2025 is cited only for the hybrid soft-joints-plus-endoskeleton argument, its tactile layers being out of mechanical scope. The duplicate 2005 DukeSpace record of the same Carrozza work carries no DOI and no arXiv id, so the schema cannot cite it.
