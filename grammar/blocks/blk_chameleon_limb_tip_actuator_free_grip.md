---
id: blk_chameleon_limb_tip_actuator_free_grip
name: Chameleon limb-tip actuator-free grip
organism: Chamaeleonidae (chameleon), grasping limb tip acting as a prehensile hand
  at the end of a leg
structure: A soft gripper integrated into the tip of each leg of a four-legged robot,
  sized to fit the leg tip envelope and containing no actuator of its own. It is added
  to a chassis whose legs were previously observed to slide on the contact surface.
function: It prevents relative sliding between the leg and the surface, which was
  degrading the locomotion of the chameleon-inspired prototype. The transferable idea
  for a cleaning tool is a passive tip that turns push force into grip instead of
  slip while the tool presses and drags across a curved surface.
mechanism: Grip comes from the load the limb already applies, so no pneumatic or hydraulic
  actuator has to be routed to the tip, which the authors cite as both a size restriction
  and a deliberate avoidance of those actuator types. The design is validated by simulating
  the gripper and running a finite element analysis, which the authors say gives insight
  into the soft gripper model; no physical test or force measurement is reported in
  the abstract. For a brick this is a passive compliant tip whose contact area, and
  therefore friction, grows with normal load and which recovers when the load is released.
bio_scale_mm:
- 10.0
- 30.0
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: tip_pad_diameter
  min: 15
  max: 35
  unit: mm
  note: footprint of a leg-tip or tool-backing pad; source gives no dimension
- name: soft_section_thickness
  min: 1
  max: 4
  unit: mm
  note: FEA-tuned wall of the soft body; no numeric value in the text I read
- name: press_on_travel
  min: 1
  max: 8
  unit: mm
  note: compliance travel that builds real contact area as load rises
- name: conformity_of_contact
  min: 0.3
  max: 0.9
  unit: fraction
  note: proposed template span; what a printed pad must achieve to keep the surface
    from sliding
references:
- doi: 10.1109/icmeae55138.2021.00022
  arxiv: null
  title: Design of a Non-Actuator Soft Gripper for a Chameleon-Like Robot
  year: 2021
  resolved: true
tags:
- grasp
- conform
- reach
- lock
confidence: 0.4
status: verified
restricted: false
notes: 'Overlap: pad_plain (plain soft pad, infill-graded friction) and pad_tread
  (knurled friction insert) already carry the friction-face idea; this card''s distinct
  content is that the grip is entirely passive and load-derived at a limb tip, i.e.
  a bracing brick rather than a gripping brick, plus the design constraint of no actuator
  at the tip. Confidence is low because the source reports only finite element analysis
  - no printed part, no measured force, no slip threshold - so the mechanism is asserted,
  not demonstrated. Abstract only; no full text was supplied for this DOI. bio_scale_mm
  unsourced estimate. print_scale_mm [15, 35] mm keeps it as a fingertip-sized swap-in
  pad. Nothing here satisfies the FDM-evidence requirement, so this card belongs to
  the plain ''insect, plant, reptile and mollusc mechanisms'' class, not the ''FDM
  builds of reptile mechanisms'' class.'
provenance:
  query: chameleon inspired gripper
  seed: c009
  source: openalex
  worker: c009
  batch: 4
---

# Chameleon limb-tip actuator-free grip

Organism: Chamaeleonidae (chameleon), grasping limb tip acting as a prehensile hand at the end of a leg.

Structure. A soft gripper integrated into the tip of each leg of a four-legged robot, sized to fit the leg tip envelope and containing no actuator of its own. It is added to a chassis whose legs were previously observed to slide on the contact surface.

Function. It prevents relative sliding between the leg and the surface, which was degrading the locomotion of the chameleon-inspired prototype. The transferable idea for a cleaning tool is a passive tip that turns push force into grip instead of slip while the tool presses and drags across a curved surface.

Mechanism. Grip comes from the load the limb already applies, so no pneumatic or hydraulic actuator has to be routed to the tip, which the authors cite as both a size restriction and a deliberate avoidance of those actuator types. The design is validated by simulating the gripper and running a finite element analysis, which the authors say gives insight into the soft gripper model; no physical test or force measurement is reported in the abstract. For a brick this is a passive compliant tip whose contact area, and therefore friction, grows with normal load and which recovers when the load is released.

Scale: organism 10 to 30 mm; proposed brick 15 to 35 mm.

References:
- Design of a Non-Actuator Soft Gripper for a Chameleon-Like Robot (2021), doi:10.1109/icmeae55138.2021.00022

Notes. Overlap: pad_plain (plain soft pad, infill-graded friction) and pad_tread (knurled friction insert) already carry the friction-face idea; this card's distinct content is that the grip is entirely passive and load-derived at a limb tip, i.e. a bracing brick rather than a gripping brick, plus the design constraint of no actuator at the tip. Confidence is low because the source reports only finite element analysis - no printed part, no measured force, no slip threshold - so the mechanism is asserted, not demonstrated. Abstract only; no full text was supplied for this DOI. bio_scale_mm unsourced estimate. print_scale_mm [15, 35] mm keeps it as a fingertip-sized swap-in pad. Nothing here satisfies the FDM-evidence requirement, so this card belongs to the plain 'insect, plant, reptile and mollusc mechanisms' class, not the 'FDM builds of reptile mechanisms' class.
