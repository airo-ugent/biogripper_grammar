---
id: blk_lateral_friction_patterning_across_the
name: Lateral friction patterning across the pad
organism: Homo sapiens (fingertip pad skin sliding over a surface)
structure: The outer skin of the fingertip is a thin viscoelastic sheet bonded to
  a softer pulp, so tangential tractions applied across its contact footprint are
  redistributed through the sheet before they reach the receptors. A contact whose
  friction is not uniform therefore shears and stretches the skin in a pattern that
  follows the layout of the friction field rather than its average level.
function: It is how a sliding finger separates shape and path information from a plain
  change in drag, which underlies texture and contour discrimination in active touch.
  For a wiping brick it means the pad face can be given a friction layout that steers
  the shear field - and with it a cloth edge, a cleaning medium or loosened debris
  - sideways rather than straight back along the stroke.
mechanism: Friction steps that occur one after another along the sliding direction
  introduce almost no transitory compression or stretching of the pad, so they read
  like ordinary friction modulation. Distributing different friction across the sliding
  direction instead produces pattern-dependent shearing of the fingertip skin, because
  adjacent strips of the contact are dragged at different rates. A printed pad reproduces
  the same thing by putting laterally alternating high- and low-friction material,
  graded infill or taped patches in the face that meets the surface.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: Pattern orientation relative to sliding direction
  min: 0
  max: 90
  unit: deg
  note: 0 = friction steps in sequence along the slide (little skin warping); 90 =
    friction distributed across the slide (pattern-dependent shear)
- name: Distinct friction layouts tested
  min: 6
  max: 6
  unit: count
  note: six flat physical samples with different spatial distributions of friction
- name: Stripe pitch across the pad
  min: 1
  max: 10
  unit: mm
  note: ours - the source does not report the pattern pitch, only that distribution
    across the motion matters
- name: Friction transition time constant
  min: 1
  max: 10
  unit: ms
  note: features rendered in this band are what a sliding pad resolves as a change
    in drag (de Jong)
- name: Normal force at the pad
  min: null
  max: null
  unit: N
  note: not reported; rendered friction varies with normal force and skin hydration,
    which sets how well a printed pattern reads through a wet or dusty cloth (Grigorii
    and Colgate)
- name: Wipe stroke length
  min: 10
  max: 60
  unit: mm
  note: ours, matched to unidirectional fingertip strokes of a few centimetries on
    a surface, which is the movement the sources single out as the common human case
references:
- doi: null
  arxiv: '2411.05769'
  title: Effects of Distributed Friction Actuation During Sliding Touch
  year: 2024
  resolved: true
- doi: 10.1109/toh.2020.2972350
  arxiv: '2001.01868'
  title: Closed loop application of electroadhesion for increased precision in texture
    rendering
  year: 2020
  resolved: true
- doi: null
  arxiv: '2502.08471'
  title: Computed fingertip touch for the instrumental control of musical sound with
    an excursion on the computed retinal afterimage
  year: 2025
  resolved: true
- doi: 10.14722/ndss.2024.24618
  arxiv: '2404.09214'
  title: 'PrintListener: Uncovering the Vulnerability of Fingerprint Authentication
    via the Finger Friction Sound'
  year: 2024
  resolved: true
tags:
- wipe
- brush
- clean
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: same fingerpad shear physics as blk_anisotropic_fingertip_shear_strain_field,
  and the same face-patterning routes as blk_infill_graded_tpu_friction_face, blk_print_layer_ridge_friction_and_sealing
  and blk_two_sided_gripper_finger_friction_facing. What it adds over those is a design
  rule rather than a texture: the layout must vary ACROSS the sliding direction, because
  variation arranged along the slide produces almost no pad warping. No print evidence
  at all - the six samples are ''fabricated'' by an unstated route, which is not a
  print, so both evidence lists are empty and this card is the weakest against the
  class requirement; its FDM case is the ordinary multi-material printability of a
  patterned pad face, stated as ours. Ridge-contact friction sound (Zhou et al.) is
  cited only as evidence that a ridged sliding pad emits a readable friction signature,
  a possible cheap slip readout; it is a side-channel attack paper and offers nothing
  on structure. Uncertainty about wet skin: the pad patterns here were tested dry
  on human fingers, and the cleaning mission is wet, which the electroadhesion source
  names as a first-order disturbance.'
provenance:
  query: fingertip friction
  seed: g007
  source: arxiv
  worker: g007
  batch: 3
---

# Lateral friction patterning across the pad

Organism: Homo sapiens (fingertip pad skin sliding over a surface).

Structure. The outer skin of the fingertip is a thin viscoelastic sheet bonded to a softer pulp, so tangential tractions applied across its contact footprint are redistributed through the sheet before they reach the receptors. A contact whose friction is not uniform therefore shears and stretches the skin in a pattern that follows the layout of the friction field rather than its average level.

Function. It is how a sliding finger separates shape and path information from a plain change in drag, which underlies texture and contour discrimination in active touch. For a wiping brick it means the pad face can be given a friction layout that steers the shear field - and with it a cloth edge, a cleaning medium or loosened debris - sideways rather than straight back along the stroke.

Mechanism. Friction steps that occur one after another along the sliding direction introduce almost no transitory compression or stretching of the pad, so they read like ordinary friction modulation. Distributing different friction across the sliding direction instead produces pattern-dependent shearing of the fingertip skin, because adjacent strips of the contact are dragged at different rates. A printed pad reproduces the same thing by putting laterally alternating high- and low-friction material, graded infill or taped patches in the face that meets the surface.

Scale: organism 10 to 20 mm; proposed brick 20 to 45 mm.

References:
- Effects of Distributed Friction Actuation During Sliding Touch (2024), arXiv:2411.05769
- Closed loop application of electroadhesion for increased precision in texture rendering (2020), doi:10.1109/toh.2020.2972350
- Computed fingertip touch for the instrumental control of musical sound with an excursion on the computed retinal afterimage (2025), arXiv:2502.08471
- PrintListener: Uncovering the Vulnerability of Fingerprint Authentication via the Finger Friction Sound (2024), doi:10.14722/ndss.2024.24618

Notes. Overlap: same fingerpad shear physics as blk_anisotropic_fingertip_shear_strain_field, and the same face-patterning routes as blk_infill_graded_tpu_friction_face, blk_print_layer_ridge_friction_and_sealing and blk_two_sided_gripper_finger_friction_facing. What it adds over those is a design rule rather than a texture: the layout must vary ACROSS the sliding direction, because variation arranged along the slide produces almost no pad warping. No print evidence at all - the six samples are 'fabricated' by an unstated route, which is not a print, so both evidence lists are empty and this card is the weakest against the class requirement; its FDM case is the ordinary multi-material printability of a patterned pad face, stated as ours. Ridge-contact friction sound (Zhou et al.) is cited only as evidence that a ridged sliding pad emits a readable friction signature, a possible cheap slip readout; it is a side-channel attack paper and offers nothing on structure. Uncertainty about wet skin: the pad patterns here were tested dry on human fingers, and the cleaning mission is wet, which the electroadhesion source names as a first-order disturbance.
