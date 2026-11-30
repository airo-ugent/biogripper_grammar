---
id: blk_radially_anisotropic_friction_spiral
name: Radially anisotropic friction spiral stroke
organism: None (point-mass dynamics on a horizontal plane with dry friction that is
  anisotropic yet invariant under rotation of the plane)
structure: A friction face whose easy direction rotates around a centre - a spiral
  or concentric ridge/bristle layout - instead of holding one fixed axis.
function: A body dragged over it can wind around the pattern centre instead of sliding
  straight, converting a single linear pull into a rotating sweep that reaches into
  corners.
mechanism: Anisotropic dry friction is not antiparallel to velocity, so even a rotationally
  symmetric interface can exert a persistent turning moment; the paper proves a motion
  whose trajectory turns about the centre of symmetry infinitely many times in finite
  time. That is a singular idealisation for a point mass, so the transferable claim
  for a print is only the sign of the effect - a straight pull producing rotation
  - not a spin rate or an infinite winding.
bio_scale_mm:
- 1.0
- 50.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: spiral arm count
  min: null
  max: null
  unit: '-'
  note: not in source; the model assumes continuous rotational symmetry, which a print
    approximates with N arms
- name: ridge lean within the pattern
  min: 30
  max: 70
  unit: deg
  note: my value, borrowed from the directional-friction literature; the source is
    a friction law, not a geometry
- name: pattern radius
  min: 20
  max: 45
  unit: mm
  note: proposed, to fit a 40-90 mm printed disc tip
- name: pull speed
  min: null
  max: null
  unit: mm/s
  note: the effect competes with inertia and with any tangential compliance; not quantified
    in the abstract
- name: normal load
  min: null
  max: null
  unit: N
  note: not in source
references:
- doi: null
  arxiv: '2103.05446'
  title: On a Strange Motion in the System with Anisotropic Dry Friction
  year: 2021
  resolved: true
tags:
- wipe
- brush
- clean
- reach
confidence: 0.3
status: verified
restricted: false
notes: 'Abstract only, and the abstract contains no geometry, no material and no printing;
  this is the weakest card in the batch and I have scored it accordingly. Kept because
  it is the only rotational-anisotropy geometry the seed offered and it is cheap to
  test as a template variant of a spiral-bristled disc. Overlap: blk_bristle_layout_switches_translation_to_spin
  (the engineered version of the same idea), blk_counter_rotating_disc_and_annulus_brush,
  blk_rotational_layer_jamming_printed_finger. bio_scale_mm and print_scale_mm are
  both my placeholders; the paper is a dynamical-systems result and the finite-time
  infinite revolution is not something a gripper should be designed to reach. No FDM
  or other printing evidence.'
provenance:
  query: anisotropic friction
  seed: g005
  source: arxiv
  worker: g005
  batch: 3
---

# Radially anisotropic friction spiral stroke

Organism: None (point-mass dynamics on a horizontal plane with dry friction that is anisotropic yet invariant under rotation of the plane).

Structure. A friction face whose easy direction rotates around a centre - a spiral or concentric ridge/bristle layout - instead of holding one fixed axis.

Function. A body dragged over it can wind around the pattern centre instead of sliding straight, converting a single linear pull into a rotating sweep that reaches into corners.

Mechanism. Anisotropic dry friction is not antiparallel to velocity, so even a rotationally symmetric interface can exert a persistent turning moment; the paper proves a motion whose trajectory turns about the centre of symmetry infinitely many times in finite time. That is a singular idealisation for a point mass, so the transferable claim for a print is only the sign of the effect - a straight pull producing rotation - not a spin rate or an infinite winding.

Scale: organism 1 to 50 mm; proposed brick 40 to 90 mm.

References:
- On a Strange Motion in the System with Anisotropic Dry Friction (2021), arXiv:2103.05446

Notes. Abstract only, and the abstract contains no geometry, no material and no printing; this is the weakest card in the batch and I have scored it accordingly. Kept because it is the only rotational-anisotropy geometry the seed offered and it is cheap to test as a template variant of a spiral-bristled disc. Overlap: blk_bristle_layout_switches_translation_to_spin (the engineered version of the same idea), blk_counter_rotating_disc_and_annulus_brush, blk_rotational_layer_jamming_printed_finger. bio_scale_mm and print_scale_mm are both my placeholders; the paper is a dynamical-systems result and the finite-time infinite revolution is not something a gripper should be designed to reach. No FDM or other printing evidence.
