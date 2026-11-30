---
id: blk_chameleon_tongue_wrap_around_pad
name: Chameleon tongue wrap-around pad
organism: Chamaeleonidae (chameleon), tongue tip that conforms to and encloses prey
structure: A soft cone (frustum) pad whose rim and sloping side drape over whatever
  it is pressed against. In the robotic version the pad caps a piston that divides
  a double-acting cylinder into two chambers, the second chamber carrying the pad.
function: The chameleon tongue adapts to the shape and size of the prey and firmly
  encloses it so it cannot slip off in transit. The gripper uses the same enclosure
  to pick novel objects in dense clutter with a form fit rather than a pinch.
mechanism: 'Pressing the pad onto an object makes an airtight contact, so atmosphere
  supplies a suction term the paper writes as max(Fvac) = p_air*pi*R_G^2. Further
  pressure behind the pad drives the conical skirt to wrap the object, adding a friction
  term max(Fwrap) = mu*p_in*pi*l*(r_G + R_G) along the slant height, with an inflation
  term that peaks at zero. Pad deformation is bounded by geometry: the deformed slope
  may never exceed the free-state slope and neighbouring contact-mesh points may not
  separate by more than the step size, which is what makes the drape predictable enough
  to simulate.'
bio_scale_mm:
- 10.0
- 30.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- vacuum
parameters:
- name: pad_base_radius_R_G
  min: 10
  max: 30
  unit: mm
  note: source defines R_G as the bottom radius of the pad frustum but the text I
    read tabulates no value; span is my proposal
- name: pad_head_radius_r_G
  min: 4
  max: 18
  unit: mm
  note: distal radius; sets how small an object the rim can start to close over
- name: pad_height_H
  min: 8
  max: 25
  unit: mm
  note: frustum altitude; taller skirt wraps taller objects
- name: slant_height_l
  min: 9
  max: 35
  unit: mm
  note: l = sqrt((R_G - r_G)^2 + H^2) in the source; wrap friction scales with it
- name: chamber_pressure_p_in
  min: 50
  max: 300
  unit: kPa
  note: paper uses p_in as a symbol only; span chosen so a shop-air-grade TPU pad
    does not burst
- name: contact_friction_mu
  min: 0.3
  max: 1.2
  unit: dimensionless
  note: Coulomb mu on the contact surface in the source's model; on a printed pad
    it is set by the tread face, not by the shape
- name: gripping_step_s
  min: 1
  max: 10
  unit: mm
  note: press-on travel that guarantees tight pad-to-object contact (the source's
    s_r > 0, metric mm)
- name: max_wrap_slope
  min: 20
  max: 60
  unit: deg
  note: free-state slope of the skirt, which the deformed pad may not exceed; derived
    from R_G, r_G, H
references:
- doi: 10.1109/lra.2022.3229237
  arxiv: null
  title: 'BIG-Net: Deep Learning for Grasping With a Bio-Inspired Soft Gripper'
  year: 2022
  resolved: true
tags:
- grasp
- wrap
- conform
- capture
- adhere
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: nearest library bricks are pad_pocket (soft pad with a sensor pocket),
  pad_core (conforming pad bodies) and pad_tread (friction face). What this card adds
  over them is the explicit three-term force split (vacuum + wrap friction + inflation)
  and the two deformation limits (slope ceiling, neighbour-point step) that a template
  could encode directly. No print evidence at all: the source''s pad is silicone and
  its fabrication route is never stated, so it goes in neither evidence list rather
  than being guessed as cast-in-printed-mould. Reported numbers are perception metrics,
  not grip forces: 94% success on random household items in clutter, 86% on adversarial
  items, 25 ms inference; no newton values are given in the text I read. bio_scale_mm
  [10, 30] mm is my estimate for a chameleon tongue-to-prey contact, not a source
  measurement - no paper in this seed reports the animal''s dimensions. print_scale_mm
  [20, 45] mm chosen so the pad stays in the library''s fingertip range (pad_* 8-30
  mm, tip_* up to 30 mm) and can swap onto an existing finger without a new mount.
  Parameters flagged ''proposed'' are template spans for a print sweep, not measured
  values.'
provenance:
  query: chameleon inspired gripper
  seed: c009
  source: openalex
  worker: c009
  batch: 4
---

# Chameleon tongue wrap-around pad

Organism: Chamaeleonidae (chameleon), tongue tip that conforms to and encloses prey.

Structure. A soft cone (frustum) pad whose rim and sloping side drape over whatever it is pressed against. In the robotic version the pad caps a piston that divides a double-acting cylinder into two chambers, the second chamber carrying the pad.

Function. The chameleon tongue adapts to the shape and size of the prey and firmly encloses it so it cannot slip off in transit. The gripper uses the same enclosure to pick novel objects in dense clutter with a form fit rather than a pinch.

Mechanism. Pressing the pad onto an object makes an airtight contact, so atmosphere supplies a suction term the paper writes as max(Fvac) = p_air*pi*R_G^2. Further pressure behind the pad drives the conical skirt to wrap the object, adding a friction term max(Fwrap) = mu*p_in*pi*l*(r_G + R_G) along the slant height, with an inflation term that peaks at zero. Pad deformation is bounded by geometry: the deformed slope may never exceed the free-state slope and neighbouring contact-mesh points may not separate by more than the step size, which is what makes the drape predictable enough to simulate.

Scale: organism 10 to 30 mm; proposed brick 20 to 45 mm.

References:
- BIG-Net: Deep Learning for Grasping With a Bio-Inspired Soft Gripper (2022), doi:10.1109/lra.2022.3229237

Notes. Overlap: nearest library bricks are pad_pocket (soft pad with a sensor pocket), pad_core (conforming pad bodies) and pad_tread (friction face). What this card adds over them is the explicit three-term force split (vacuum + wrap friction + inflation) and the two deformation limits (slope ceiling, neighbour-point step) that a template could encode directly. No print evidence at all: the source's pad is silicone and its fabrication route is never stated, so it goes in neither evidence list rather than being guessed as cast-in-printed-mould. Reported numbers are perception metrics, not grip forces: 94% success on random household items in clutter, 86% on adversarial items, 25 ms inference; no newton values are given in the text I read. bio_scale_mm [10, 30] mm is my estimate for a chameleon tongue-to-prey contact, not a source measurement - no paper in this seed reports the animal's dimensions. print_scale_mm [20, 45] mm chosen so the pad stays in the library's fingertip range (pad_* 8-30 mm, tip_* up to 30 mm) and can swap onto an existing finger without a new mount. Parameters flagged 'proposed' are template spans for a print sweep, not measured values.
