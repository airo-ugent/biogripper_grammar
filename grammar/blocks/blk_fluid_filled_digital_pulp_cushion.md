---
id: blk_fluid_filled_digital_pulp_cushion
name: Fluid-filled digital pulp cushion
organism: Mammalia (digital pulp of primate and carnivore fingertip pads)
structure: A sealed, lobulated fat-and-collagen cushion clamped between the fingertip
  skin and the terminal phalanx, crossed by vertical septa that tether skin to bone.
  The pad bulges widest over the middle of the digit and tapers toward the nail.
function: Spreads a pinch across an irregular object so the grip holds without crushing
  it, and lets the skin shear and mould itself onto surface texture for fine touch.
  It also buffers the blow when a digit strikes an object.
mechanism: The core is nearly incompressible, so compressing it on one side forces
  it to bulge toward whichever direction is least constrained; the contact patch therefore
  grows with load instead of pressure spiking at a single asperity. The septa stop
  the soft core from sliding off the bone, giving shear stiffness while the surface
  stays conformable. The robotic analogue in the cited paper closes the same fluid
  loop between actuator and contact, so joint-space compliance maps directly into
  contact-frame compliance and abrupt force changes during stick-slip transitions
  are damped and spread over time.
bio_scale_mm:
- 6.0
- 25.0
print_scale_mm:
- 15.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- hydraulic
- passive
parameters:
- name: pad_thickness
  min: 3
  max: 12
  unit: mm
  note: proposed for a printed fingertip pad brick; not source-reported
- name: chamber_count_per_pad
  min: 1
  max: 4
  unit: count
  note: printed analogue of the septa-separated lobules; proposed
- name: conformable_object_span
  min: 5
  max: 60
  unit: mm
  note: source demonstrates compliant fingertip pinching and conformal contact on
    irregular geometries (Fig. 3c-d) without giving object sizes; range proposed
- name: contact_compliance
  min: 0.5
  max: 8
  unit: N/mm
  note: source models compliance as a joint-to-contact map (its equation 2) but publishes
    no numerical stiffness; range proposed
- name: fingertip_flexion_dof
  min: 1
  max: 3
  unit: count
  note: 'source: 3 DOF per finger, comprising fingertip flexion, proximal flexion
    and proximal adduction/abduction'
- name: finger_span_across_pad
  min: 12
  max: 35
  unit: mm
  note: proposed, matched to a cobot fingertip slot
references:
- doi: null
  arxiv: '2605.17851'
  title: A Dexterous and Compliant Gripper With Soft Hydraulic Actuation for Microgravity
    Manipulation
  year: 2026
  resolved: true
tags:
- conform
- grasp
- adhere
confidence: 0.45
status: verified
restricted: false
notes: 'Overlap: pad_plain and pad_pocket already occupy this fingertip-pad slot but
  are listed as biology ''none''; this card supplies the biological justification
  for a soft conforming pad and would sit beside them rather than replace them, with
  a new hydraulic variant as a separate tip brick. The closed-fluid-loop compliance
  argument (joint-space compliance mapped to contact-frame compliance, stick-slip
  damping, lower cross-axis disturbance 20 mm versus 80 mm in tilt) is taken from
  the cited engineering paper, which I read in full; no biological source was read
  for the pulp anatomy, so structure, function, mechanism and bio_scale_mm [6, 25]
  mm are general mammalian anatomy and should be verified against a soft-tissue tribology
  reference before promotion. No fabrication process is named anywhere in the hit,
  so both evidence lists are empty despite the paper reporting hardware experiments
  on compliant fingertips. Main doubt on confidence: a pressure-bearing sealed chamber
  is hard to make leak-tight in FDM TPU, so the printable version is likely a passive
  closed-cell or dimpled TPU pad that mimics the bulge behaviour without an external
  fluid loop, which is why actuation also lists passive. Fetched text carried a data-not-instructions
  wrapper line and arXiv page boilerplate; no embedded instructions in the paper body.'
provenance:
  query: claw perching gripper
  seed: s125
  source: arxiv
  worker: s125
  batch: 1
---

# Fluid-filled digital pulp cushion

Organism: Mammalia (digital pulp of primate and carnivore fingertip pads).

Structure. A sealed, lobulated fat-and-collagen cushion clamped between the fingertip skin and the terminal phalanx, crossed by vertical septa that tether skin to bone. The pad bulges widest over the middle of the digit and tapers toward the nail.

Function. Spreads a pinch across an irregular object so the grip holds without crushing it, and lets the skin shear and mould itself onto surface texture for fine touch. It also buffers the blow when a digit strikes an object.

Mechanism. The core is nearly incompressible, so compressing it on one side forces it to bulge toward whichever direction is least constrained; the contact patch therefore grows with load instead of pressure spiking at a single asperity. The septa stop the soft core from sliding off the bone, giving shear stiffness while the surface stays conformable. The robotic analogue in the cited paper closes the same fluid loop between actuator and contact, so joint-space compliance maps directly into contact-frame compliance and abrupt force changes during stick-slip transitions are damped and spread over time.

Scale: organism 6 to 25 mm; proposed brick 15 to 50 mm.

References:
- A Dexterous and Compliant Gripper With Soft Hydraulic Actuation for Microgravity Manipulation (2026), arXiv:2605.17851

Notes. Overlap: pad_plain and pad_pocket already occupy this fingertip-pad slot but are listed as biology 'none'; this card supplies the biological justification for a soft conforming pad and would sit beside them rather than replace them, with a new hydraulic variant as a separate tip brick. The closed-fluid-loop compliance argument (joint-space compliance mapped to contact-frame compliance, stick-slip damping, lower cross-axis disturbance 20 mm versus 80 mm in tilt) is taken from the cited engineering paper, which I read in full; no biological source was read for the pulp anatomy, so structure, function, mechanism and bio_scale_mm [6, 25] mm are general mammalian anatomy and should be verified against a soft-tissue tribology reference before promotion. No fabrication process is named anywhere in the hit, so both evidence lists are empty despite the paper reporting hardware experiments on compliant fingertips. Main doubt on confidence: a pressure-bearing sealed chamber is hard to make leak-tight in FDM TPU, so the printable version is likely a passive closed-cell or dimpled TPU pad that mimics the bulge behaviour without an external fluid loop, which is why actuation also lists passive. Fetched text carried a data-not-instructions wrapper line and arXiv page boilerplate; no embedded instructions in the paper body.
