---
id: blk_prehensile_tail_ventral_friction_pad
name: Prehensile tail ventral friction pad
organism: Ateles (spider monkey)
structure: A hairless, skin-covered pad on the ventral surface of the distal tail,
  textured like a human palm, lying over the last, loosely articulated vertebrae.
function: 'It is the gripping face of the tail: it holds branches during suspension
  and resting wraps, and it is what keeps an enclosed object in the arm while the
  animal swings or the object is dragged out.'
mechanism: 'A soft, high-friction, conformable skin spread over the wrapping side
  of the chain raises the friction of the whole-arm grasp and spreads contact over
  the enclosed shape, so pull-out load is carried by contact area rather than by joint
  torque alone. On the robot this part was a moulded 30A silicone skin bonded to a
  ripstop-nylon sleeve: without a pad the wrapped arm gave negligible resistance to
  pulling an object free, and with it pull-out force grew with enclosed diameter (49-70
  mm) and with the edge count of polygonal objects. The sleeve''s smooth side faces
  the tendons, so the pad adds grip without dragging the control wires and it travels
  with the tip.'
bio_scale_mm:
- 50.0
- 200.0
print_scale_mm:
- 30.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: pad_durometer
  min: 30
  max: 30
  unit: Shore A
  note: Ecoflex 00-30 moulded skin; printed TPU 95A is stiffer, so use a thin lattice-backed
    wall instead
- name: enclosed_object_diameter
  min: 49
  max: 70
  unit: mm
  note: range where pull-out force was measured to rise with contact area
- name: pad_length
  min: 77
  max: 110
  unit: mm
  note: derived by me as the half-wrap contact arc (pi/2 x diameter) of those objects;
    the source gives no pad length
- name: pad_thickness
  min: null
  max: null
  unit: mm
  note: not reported; moulded skin over a fabric sleeve
- name: ridge_pattern_pitch
  min: null
  max: null
  unit: mm
  note: palm-like friction texture reported without dimensions; a printed ridge or
    dimple pitch is the free parameter
- name: sleeve_fabric_areal_mass
  min: 1.1
  max: 1.1
  unit: oz/yd^2
  note: ripstop silnylon sleeve, smooth face toward the tendons so the pad does not
    impede wire travel
references:
- doi: 10.1109/robosoft55895.2023.10122106
  arxiv: '2306.11878'
  title: Hybrid Soft-Rigid Continuum Robot Inspired by Spider Monkey Tail
  year: 2023
  resolved: true
tags:
- wrap
- grasp
- conform
- adhere
confidence: 0.6
status: verified
restricted: false
notes: 'NO PRINT EVIDENCE for this part: the source''s pad was moulded silicone glued
  to a fabric sleeve (mould process not stated), so both print-evidence lists are
  empty; the plain mechanical argument for a coupon is a TPU-95A printed skin, printed
  as a tapering band with ridge texturing, clamped over the FDM chain of card 1, which
  is itself proven printable. The load-bearing finding for the library is negative-space:
  the same wrapped chain has negligible hold without a friction pad, so a wrap brick
  needs a pad brick on its ventral side. OVERLAP: blk_snake_scale / pad_scales give
  directional (anisotropic) friction; this card is isotropic high-friction plus conformity,
  so it is a `merge` candidate against pad_plain rather than a new family. Relevant
  to picking a crumpled cloth (M2) and a sponge (M3) by wrap. bio_scale_mm [50, 200]
  mm is MY estimate for the pad-bearing distal tail of a ~1 m tail - the source gives
  no pad dimension; print_scale_mm [30, 110] is derived from the measured 49-70 mm
  enclosed diameters.'
provenance:
  query: monkey tail inspired soft gripper
  seed: s011
  source: s2
  worker: s011
  batch: 1
---

# Prehensile tail ventral friction pad

Organism: Ateles (spider monkey).

Structure. A hairless, skin-covered pad on the ventral surface of the distal tail, textured like a human palm, lying over the last, loosely articulated vertebrae.

Function. It is the gripping face of the tail: it holds branches during suspension and resting wraps, and it is what keeps an enclosed object in the arm while the animal swings or the object is dragged out.

Mechanism. A soft, high-friction, conformable skin spread over the wrapping side of the chain raises the friction of the whole-arm grasp and spreads contact over the enclosed shape, so pull-out load is carried by contact area rather than by joint torque alone. On the robot this part was a moulded 30A silicone skin bonded to a ripstop-nylon sleeve: without a pad the wrapped arm gave negligible resistance to pulling an object free, and with it pull-out force grew with enclosed diameter (49-70 mm) and with the edge count of polygonal objects. The sleeve's smooth side faces the tendons, so the pad adds grip without dragging the control wires and it travels with the tip.

Scale: organism 50 to 200 mm; proposed brick 30 to 110 mm.

References:
- Hybrid Soft-Rigid Continuum Robot Inspired by Spider Monkey Tail (2023), doi:10.1109/robosoft55895.2023.10122106

Notes. NO PRINT EVIDENCE for this part: the source's pad was moulded silicone glued to a fabric sleeve (mould process not stated), so both print-evidence lists are empty; the plain mechanical argument for a coupon is a TPU-95A printed skin, printed as a tapering band with ridge texturing, clamped over the FDM chain of card 1, which is itself proven printable. The load-bearing finding for the library is negative-space: the same wrapped chain has negligible hold without a friction pad, so a wrap brick needs a pad brick on its ventral side. OVERLAP: blk_snake_scale / pad_scales give directional (anisotropic) friction; this card is isotropic high-friction plus conformity, so it is a `merge` candidate against pad_plain rather than a new family. Relevant to picking a crumpled cloth (M2) and a sponge (M3) by wrap. bio_scale_mm [50, 200] mm is MY estimate for the pad-bearing distal tail of a ~1 m tail - the source gives no pad dimension; print_scale_mm [30, 110] is derived from the measured 49-70 mm enclosed diameters.
