---
id: blk_twist_to_wrap_inextensible_fabric_sleeve
name: Twist-to-wrap inextensible fabric sleeve
organism: none stated (motor-driven fabric tube; twist coiling of plant tendrils is
  my analogy, not the source's claim)
structure: A tubular sleeve of inextensible fabric around a soft backing layer, driven
  at one end by a motor; three variants were made with foam padding, spandex and food-safe
  cotton cheesecloth.
function: Envelops a soft, irregular object with uniform pressure and low peak force,
  then opens again to release it intact.
mechanism: Twisting the tube takes up its own length, so the sleeve buckles inward
  and closes around whatever is inside instead of squeezing it from outside; the inextensible
  weave converts rotation into uniform radial closure. Elasticity and compressibility
  of the tube wall set how gently the wrap lands, which is why three wall materials
  were tried. Detachment and release are separate phases, so the sleeve can hold while
  a stem is torn free and then drop the fruit.
bio_scale_mm:
- 12.0
- 20.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: sleeve wall variant
  min: null
  max: null
  unit: '-'
  note: 'three discrete choices: foam padding (compliant), spandex (elastic), cotton
    cheesecloth (inextensible, food-safe); a stiffness/compliance axis for the print'
- name: detach success rate
  min: 82
  max: 82
  unit: '%'
  note: blackberry detachment with the proposed gripper
- name: release success rate
  min: 95
  max: 95
  unit: '%'
  note: clean drop after the wrap
- name: twist rotation to close
  min: null
  max: null
  unit: deg
  note: not reported in the abstract; the axis a printed template would sweep
references:
- doi: 10.1109/lra.2024.3505813
  arxiv: '2403.17099'
  title: 'Berry Twist: a Twisting-Tube Soft Robotic Gripper for Blackberry Harvesting'
  year: 2024
  resolved: true
tags:
- wrap
- grasp
- conform
- capture
confidence: 0.55
status: verified
restricted: false
notes: 'Abstract only, no full text for this hit, so structure/function/mechanism
  are read off the abstract and every geometric parameter is null; that is why confidence
  is modest. bio_scale_mm is the blackberry-sized target the sleeve envelopes, not
  an organism appendage. print_scale_mm 30-60 mm is a wrist-mounted wrap collar that
  can close around a sponge ball or a soft-media pod. Proposed FDM route: a print-in-place
  helical or diamond-pattern mesh tube (PETG, thin walls) that cannot stretch axially
  but hinges, driven by a rotation at one rim while the other rim is held; the risk
  is that a printed mesh shears instead of taking up length, so the sleeve may need
  a non-stretch filament liner. OVERLAP: complements log_spiral and taper (tapered
  enveloping appendage) but adds a twist-driven closing degree of freedom, which no
  existing brick has; also adjacent to jamming_string as another tendon/twist-style
  jamming-free variable-stiffness member.'
provenance:
  query: fabric gripper
  seed: s178
  source: arxiv
  worker: s178
  batch: 1
---

# Twist-to-wrap inextensible fabric sleeve

Organism: none stated (motor-driven fabric tube; twist coiling of plant tendrils is my analogy, not the source's claim).

Structure. A tubular sleeve of inextensible fabric around a soft backing layer, driven at one end by a motor; three variants were made with foam padding, spandex and food-safe cotton cheesecloth.

Function. Envelops a soft, irregular object with uniform pressure and low peak force, then opens again to release it intact.

Mechanism. Twisting the tube takes up its own length, so the sleeve buckles inward and closes around whatever is inside instead of squeezing it from outside; the inextensible weave converts rotation into uniform radial closure. Elasticity and compressibility of the tube wall set how gently the wrap lands, which is why three wall materials were tried. Detachment and release are separate phases, so the sleeve can hold while a stem is torn free and then drop the fruit.

Scale: organism 12 to 20 mm; proposed brick 30 to 60 mm.

References:
- Berry Twist: a Twisting-Tube Soft Robotic Gripper for Blackberry Harvesting (2024), doi:10.1109/lra.2024.3505813

Notes. Abstract only, no full text for this hit, so structure/function/mechanism are read off the abstract and every geometric parameter is null; that is why confidence is modest. bio_scale_mm is the blackberry-sized target the sleeve envelopes, not an organism appendage. print_scale_mm 30-60 mm is a wrist-mounted wrap collar that can close around a sponge ball or a soft-media pod. Proposed FDM route: a print-in-place helical or diamond-pattern mesh tube (PETG, thin walls) that cannot stretch axially but hinges, driven by a rotation at one rim while the other rim is held; the risk is that a printed mesh shears instead of taking up length, so the sleeve may need a non-stretch filament liner. OVERLAP: complements log_spiral and taper (tapered enveloping appendage) but adds a twist-driven closing degree of freedom, which no existing brick has; also adjacent to jamming_string as another tendon/twist-style jamming-free variable-stiffness member.
