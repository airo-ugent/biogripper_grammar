---
id: blk_compliance_switched_adhesion_on_off_gate
name: Compliance-switched adhesion on-off gate
organism: None claimed - an engineered compliance-control mechanism abstracted from
  the way animal pads manage contact by stiffening and softening
structure: An adhesive skin made of a material whose stiffness changes by orders of
  magnitude across a stimulus threshold (a shape memory polymer or a composite), bonded
  to a carrier, so the same surface can be either compliant enough to conform and
  stick or stiff enough to bridge only its own asperities and let go.
function: Turns adhesion on and off without moving parts, vacuum or peel motion, and
  with an arbitrarily large ratio between the engaged and released states - the 'reversibility'
  metric the dry-adhesive reviews treat as the practical number for handling, robot
  grippers and wearable sensors.
mechanism: 'Adhesion at this scale is a contest for control of elastic energy: intimate
  molecular contact must be cheap to make and expensive to keep once you want release.
  A compliant state lets the pattern conform and the contact grow, giving high pull-off;
  a stiff state cannot follow the substrate, so real contact area and pull-off collapse.
  The reviews present this as the same compliance-control principle that governs ordinary
  micropatterned adhesives, only made switchable, with stimuli-responsive materials
  and composites as the lever.'
bio_scale_mm:
- 14.7
- 15.4
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- other
- sma
- passive
parameters:
- name: reversibility, maximum to minimum adhesion
  min: null
  max: null
  unit: ratio
  note: The metric Eisenhaure and Kim 2017 define as maximum divided by minimum adhesion.
    A 2017 University of Illinois dissertation in the same hit list reports roughly
    7 MPa engaged and about 0 MPa released for a thermoset epoxy shape-memory polymer,
    but that record carries no DOI or arXiv id in the hit file, so I cannot attach
    it as a reference - treat the figure as unlinked context
- name: adhesion to preload ratio achieved by a moulded wedge pad
  min: 1.0
  max: 1.5
  unit: dimensionless
  note: 'Nyanga 2025: 1,924 Pa adhesion at 1,323 Pa preload; the reviews flag low-preload
    adhesion as the thing to optimise for handling'
- name: stimulus
  min: null
  max: null
  unit: null
  note: Thermal, across the glass transition, per the Eisenhaure and Kim 2017 abstract;
    Kang 2021's abstract covers active adhesion control for grippers. Transition temperature
    not given in anything readable here
- name: switchable skin thickness
  min: 1
  max: 5
  unit: mm
  note: PROPOSED for a printed fingertip skin; no source gives one
- name: heat delivery
  min: null
  max: null
  unit: null
  note: 'Unresolved: needs an embedded resistive element or warm air, and nothing
    in this seed prints or drives such a pad. A printed TPU and PETG bi-layer with
    a real thermal path is the FDM surrogate worth testing'
references:
- doi: 10.3390/mi8040125
  arxiv: null
  title: 'A Review of the State of Dry Adhesives: Biomimetic Structures and the Alternative
    Designs They Inspire'
  year: 2017
  resolved: true
- doi: 10.3389/fmech.2021.668262
  arxiv: null
  title: 'Applications of Bioinspired Reversible Dry and Wet Adhesives: A Review'
  year: 2021
  resolved: true
tags:
- adhere
- grasp
- capture
- clean
confidence: 0.15
status: verified
restricted: false
notes: 'OVERLAP: the concept belongs to the other class of this batch - blk_* stiffness
  switching by tendon or servo - and it also sits next to blk_variable_friction_pinch_and_slide_thumb,
  blk_load_switched_roller_and_pad_friction and blk_origami_variable_friction_finger,
  which switch friction rather than adhesion. Weakest evidence card in the set: I
  have it only from the two review abstracts (Eisenhaure and Kim name shape-memory
  polymers and compliance control; Kang names controllable and active adhesion for
  grippers), the SMP detail in this batch''s hit list is an uncitable dissertation,
  and the fetched 20,000 characters of the review stop before its fabrication section.
  So both evidence lists are empty and confidence 0.15. Kept in because ''adhesion
  without vacuum that switches on and off'' is exactly what a wiping gripper needs,
  and because a thermal or bimaterial switch could be co-printed with the tread in
  card 1 - which is a hypothesis to test, not a literature claim. Organism field is
  deliberately ''none claimed'' rather than dressed up as biology; if the curator
  wants a strictly biological card here, the tree-frog and insect alternatives that
  the Eisenhaure and Kim review promises are not in the readable portion of the text.'
provenance:
  query: microwedge dry adhesive manufacturing
  seed: g022
  source: openalex
  worker: g022
  batch: 3
---

# Compliance-switched adhesion on-off gate

Organism: None claimed - an engineered compliance-control mechanism abstracted from the way animal pads manage contact by stiffening and softening.

Structure. An adhesive skin made of a material whose stiffness changes by orders of magnitude across a stimulus threshold (a shape memory polymer or a composite), bonded to a carrier, so the same surface can be either compliant enough to conform and stick or stiff enough to bridge only its own asperities and let go.

Function. Turns adhesion on and off without moving parts, vacuum or peel motion, and with an arbitrarily large ratio between the engaged and released states - the 'reversibility' metric the dry-adhesive reviews treat as the practical number for handling, robot grippers and wearable sensors.

Mechanism. Adhesion at this scale is a contest for control of elastic energy: intimate molecular contact must be cheap to make and expensive to keep once you want release. A compliant state lets the pattern conform and the contact grow, giving high pull-off; a stiff state cannot follow the substrate, so real contact area and pull-off collapse. The reviews present this as the same compliance-control principle that governs ordinary micropatterned adhesives, only made switchable, with stimuli-responsive materials and composites as the lever.

Scale: organism 14.7 to 15.4 mm; proposed brick 20 to 45 mm.

References:
- A Review of the State of Dry Adhesives: Biomimetic Structures and the Alternative Designs They Inspire (2017), doi:10.3390/mi8040125
- Applications of Bioinspired Reversible Dry and Wet Adhesives: A Review (2021), doi:10.3389/fmech.2021.668262

Notes. OVERLAP: the concept belongs to the other class of this batch - blk_* stiffness switching by tendon or servo - and it also sits next to blk_variable_friction_pinch_and_slide_thumb, blk_load_switched_roller_and_pad_friction and blk_origami_variable_friction_finger, which switch friction rather than adhesion. Weakest evidence card in the set: I have it only from the two review abstracts (Eisenhaure and Kim name shape-memory polymers and compliance control; Kang names controllable and active adhesion for grippers), the SMP detail in this batch's hit list is an uncitable dissertation, and the fetched 20,000 characters of the review stop before its fabrication section. So both evidence lists are empty and confidence 0.15. Kept in because 'adhesion without vacuum that switches on and off' is exactly what a wiping gripper needs, and because a thermal or bimaterial switch could be co-printed with the tread in card 1 - which is a hypothesis to test, not a literature claim. Organism field is deliberately 'none claimed' rather than dressed up as biology; if the curator wants a strictly biological card here, the tree-frog and insect alternatives that the Eisenhaure and Kim review promises are not in the readable portion of the text.
