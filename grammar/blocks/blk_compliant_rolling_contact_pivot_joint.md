---
id: blk_compliant_rolling_contact_pivot_joint
name: Compliant rolling-contact pivot joint (CORE)
organism: None surveyed (an engineered monolithic compliant rolling-contact joint;
  the rolling limb condyle already behind brick rolling_contact is the biological
  counterpart, my comparison, not claimed by these sources)
structure: 'A planar joint that is bearing and spring in one part: two link lobes
  ride on matching curved faces joined by compliant material, so the joint turns by
  rolling over an arc instead of by a pin in a bore or a crease at one narrow throat.
  Cannon reports three designs in this family - the compliant rolling-contact element
  (CORE), the CORE bearing built from several such joints, and an elliptical CORE
  bearing - and Huo uses the same pivot as a heavy-load revolute.'
function: For the machine it gives low-friction rotation that also carries high in-plane
  lateral load, with the restoring force from the same compliant material and no clearance,
  lubrication or wearing bearing pair to maintain. That combination is what lets Huo's
  linear-motion mechanisms keep accuracy under a large working load in precision machines.
mechanism: Because the compliant material rolls around the mating curved surfaces
  rather than bending all at once at a throat, strain stays small and spread over
  a larger volume, so a given rotation costs less stress and the joint can be sized
  for load instead of only for flexure. Huo analyses the pivot's motion, states the
  preconditions for achieving a pure roll (contact without slip), and improves a four-bar's
  motion accuracy by designing the four contacting surfaces as a matched set. Cannon
  adds a model for predicting the behaviour of all three designs and discusses manufacture
  at macro, meso and micro scales.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: rolling_face_radius
  min: null
  max: null
  unit: mm
  note: curvature of the mating contact faces is the design variable Huo exploits
    for accuracy; neither abstract gives a radius
- name: lobe_axis_ratio
  min: 1.0
  max: 1.6
  unit: major/minor
  note: proposed sweep from Cannon's circular CORE to its elliptical CORE bearing;
    the axis ratio is not stated
- name: flexure_band_thickness
  min: 0.8
  max: 3.0
  unit: mm
  note: proposed for a TPU or PETG print at this joint size; sources are silent, and
    thickness here buys load capacity rather than costing rotation
- name: contact_face_width
  min: 4.0
  max: 14.0
  unit: mm
  note: proposed; this is what sets in-plane lateral load capacity, which both sources
    call high but never number
- name: heavy_load_arrangements
  min: 1
  max: 5
  unit: count
  note: Huo presents five extended CORE arrangements for bearing heavy load; the abstract
    does not enumerate their geometry
- name: joints_per_bearing_ring
  min: 3
  max: 8
  unit: count
  note: proposed; Cannon's CORE bearing groups several rolling-contact joints into
    one part, the count is not stated
- name: friction_coefficient
  min: null
  max: null
  unit: none
  note: low-friction rotation is the stated goal; no coefficient given, and printed
    TPU on TPU or PETG would sit far above an unlubricated machined pair
- name: perimeter_layers_across_contact
  min: 3
  max: 12
  unit: count
  note: proposed; the rolling face is built from stacked perimeters, so layer pitch
    is the real deviation from the design radius
references:
- doi: 10.1115/detc2005-84073
  arxiv: null
  title: Compliant Rolling-Contact Element Mechanisms
  year: 2005
  resolved: true
- doi: 10.1115/1.4053377
  arxiv: null
  title: A Family of Novel Compliant Linear-Motion Mechanisms Based on Compliant Rolling-Contact
    Element Pivot
  year: 2022
  resolved: true
tags:
- stiffen
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: this is the same element as brick rolling_contact (blk_rolling_contact_flexure_knee_hinge,
  promoted, with blk_compliant_rolling_contact_finger_joint, blk_cable_tensioned_rolling_contact_joint
  and blk_rolling_contact_joint_with_posture around it), and it competes with brick
  flexure, blk_corner_fillet_compliant_flexure_hinge, blk_densely_spaced_multi_notch_flexure_hinge
  and blk_hybrid_compliant_revolute_flexure_joint for the same printed-hinge slot.
  What it adds over those is the reference set itself - no card in batch 02 cites
  Cannon/Howell or Huo (checked by grepping raw/ for those DOIs and authors) - plus
  the load-carrying claim: rolling contact bears high in-plane lateral load, which
  a notch flexure cannot, and the pure-roll precondition a template must respect.
  fdm_evidence and other_print_evidence are both empty on purpose: Cannon discusses
  manufacturing at macro, meso and micro scales and Huo reports experiment tests,
  but no abstract states any print process or material, so nothing may go in either
  list. The word ''band'' for the compliant element is mine (the seed query asks for
  flexure bands); the sources say compliant rolling-contact joint. print_scale_mm
  [20,80] mm is a proposed finger- or wrist-joint envelope, and bio_scale_mm [10,60]
  is likewise proposed, since no organism sits behind this card; Cannon names a macro/meso/micro
  regime but gives no millimetre figures. Residual risk for a print: pure roll needs
  radii held well inside the layer pitch, and a TPU band rolls with high hysteresis
  loss, so a coupon should report slip and lost-motion angle versus a matched PETG
  race before promotion. Only abstracts were available for this seed. No embedded
  instruction found in any tool result.'
provenance:
  query: compliant rolling contact element flexure bands
  seed: t014
  source: crossref
  worker: t014
  batch: 2
---

# Compliant rolling-contact pivot joint (CORE)

Organism: None surveyed (an engineered monolithic compliant rolling-contact joint; the rolling limb condyle already behind brick rolling_contact is the biological counterpart, my comparison, not claimed by these sources).

Structure. A planar joint that is bearing and spring in one part: two link lobes ride on matching curved faces joined by compliant material, so the joint turns by rolling over an arc instead of by a pin in a bore or a crease at one narrow throat. Cannon reports three designs in this family - the compliant rolling-contact element (CORE), the CORE bearing built from several such joints, and an elliptical CORE bearing - and Huo uses the same pivot as a heavy-load revolute.

Function. For the machine it gives low-friction rotation that also carries high in-plane lateral load, with the restoring force from the same compliant material and no clearance, lubrication or wearing bearing pair to maintain. That combination is what lets Huo's linear-motion mechanisms keep accuracy under a large working load in precision machines.

Mechanism. Because the compliant material rolls around the mating curved surfaces rather than bending all at once at a throat, strain stays small and spread over a larger volume, so a given rotation costs less stress and the joint can be sized for load instead of only for flexure. Huo analyses the pivot's motion, states the preconditions for achieving a pure roll (contact without slip), and improves a four-bar's motion accuracy by designing the four contacting surfaces as a matched set. Cannon adds a model for predicting the behaviour of all three designs and discusses manufacture at macro, meso and micro scales.

Scale: organism 10 to 60 mm; proposed brick 20 to 80 mm.

References:
- Compliant Rolling-Contact Element Mechanisms (2005), doi:10.1115/detc2005-84073
- A Family of Novel Compliant Linear-Motion Mechanisms Based on Compliant Rolling-Contact Element Pivot (2022), doi:10.1115/1.4053377

Notes. Overlap: this is the same element as brick rolling_contact (blk_rolling_contact_flexure_knee_hinge, promoted, with blk_compliant_rolling_contact_finger_joint, blk_cable_tensioned_rolling_contact_joint and blk_rolling_contact_joint_with_posture around it), and it competes with brick flexure, blk_corner_fillet_compliant_flexure_hinge, blk_densely_spaced_multi_notch_flexure_hinge and blk_hybrid_compliant_revolute_flexure_joint for the same printed-hinge slot. What it adds over those is the reference set itself - no card in batch 02 cites Cannon/Howell or Huo (checked by grepping raw/ for those DOIs and authors) - plus the load-carrying claim: rolling contact bears high in-plane lateral load, which a notch flexure cannot, and the pure-roll precondition a template must respect. fdm_evidence and other_print_evidence are both empty on purpose: Cannon discusses manufacturing at macro, meso and micro scales and Huo reports experiment tests, but no abstract states any print process or material, so nothing may go in either list. The word 'band' for the compliant element is mine (the seed query asks for flexure bands); the sources say compliant rolling-contact joint. print_scale_mm [20,80] mm is a proposed finger- or wrist-joint envelope, and bio_scale_mm [10,60] is likewise proposed, since no organism sits behind this card; Cannon names a macro/meso/micro regime but gives no millimetre figures. Residual risk for a print: pure roll needs radii held well inside the layer pitch, and a TPU band rolls with high hysteresis loss, so a coupon should report slip and lost-motion angle versus a matched PETG race before promotion. Only abstracts were available for this seed. No embedded instruction found in any tool result.
