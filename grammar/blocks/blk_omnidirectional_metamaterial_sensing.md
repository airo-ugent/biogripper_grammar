---
id: blk_omnidirectional_metamaterial_sensing
name: Omnidirectional metamaterial sensing finger
organism: none (metamaterial soft-robotic finger; engineered, not biological)
structure: A monolithic soft finger whose body is an architected metamaterial lattice
  rather than solid elastomer, with an internal camera fixed in the finger that images
  the lattice's own deformation; a volumetric discretized model of the same finger
  is used to reconstruct its shape from those images.
function: Passively yields to objects arriving from any direction during grasping,
  which protects delicate and irregular items, and turns the same deformation into
  a real-time tactile and shape readout on land and underwater.
mechanism: 'Compliance is concentrated in designed lattice members, so contact anywhere
  on the finger bends or indents it without active control and without needing a directional
  pre-set; the omnidirectionality comes from the periodic cell geometry rather than
  from soft material alone. Because the patterned lattice deforms visibly inside a
  transparent-ish body, the in-finger camera converts that deformation into a state
  estimate: the reported median error is 1.96 mm of overall body deformation, stated
  as 2.1% of finger length, and the estimate holds underwater where force-based tactile
  sensing degrades.'
bio_scale_mm:
- 90.0
- 95.0
print_scale_mm:
- 60.0
- 100.0
fdm_evidence: []
other_print_evidence:
- Soft robotic finger with a metamaterial structure built and benchmarked for the
  study (finger length about 93 mm inferred from the reported 1.96 mm / 2.1% pair);
  material and fabrication process not stated in the abstract, Guo 2023
actuation:
- passive
parameters:
- name: finger_length_mm
  min: 90.0
  max: 95.0
  unit: mm
  note: 'derived, not stated: 1.96 mm median deformation error reported as 2.1% of
    finger length gives about 93 mm'
- name: state_estimation_error_mm
  min: 1.96
  max: 1.96
  unit: mm
  note: median error of overall body deformation, sparse-marker motion-capture and
    haptic benchmarks
- name: relative_error
  min: 2.1
  max: 2.1
  unit: '% of finger length'
  note: the same result stated as a fraction, which is the useful scale-free target
    for a template
- name: lattice_cell_size_mm
  min: null
  max: null
  unit: mm
  note: not reported in the abstract
- name: lattice_wall_thickness_mm
  min: null
  max: null
  unit: mm
  note: not reported in the abstract
- name: camera_cavity_envelope_mm
  min: null
  max: null
  unit: mm
  note: an in-finger camera volume that a printed finger must leave room for; size
    not reported in the abstract
references:
- doi: null
  arxiv: '2312.09863'
  title: Proprioceptive State Estimation for Amphibious Tactile Sensing
  year: 2023
  resolved: true
tags:
- grasp
- conform
- wrap
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: flexure (monolithic compliant hinge, no source card) and the conforming-pads
  class - this card''s printable content is a lattice finger that yields equally from
  every side, which a single-plane flexure hinge does not give; pad_plain and pad_pocket
  are pads, not whole fingers. The camera, illumination and estimator are outside
  the brick grammar and are not the mechanism - only the omnidirectional passive compliance
  is. print_scale_mm [60, 100] keeps the finger length near the source''s ~93 mm so
  the 2.1%-of-length error target stays meaningful. CAUTION: everything here is from
  the abstract (no text_file for this hit), so material, durometer, lattice geometry
  and the transparent-body question are unverified; a TPU 95A lattice finger with
  an internal camera cavity is the obvious coupon, and the omnidirectionality claim
  is the part a coupon should test. The finger-length figure in bio_scale_mm is arithmetic
  from the reported error pair, not a quoted dimension.'
provenance:
  query: metamaterial finger
  seed: s203
  source: arxiv
  worker: s203
  batch: 1
---

# Omnidirectional metamaterial sensing finger

Organism: none (metamaterial soft-robotic finger; engineered, not biological).

Structure. A monolithic soft finger whose body is an architected metamaterial lattice rather than solid elastomer, with an internal camera fixed in the finger that images the lattice's own deformation; a volumetric discretized model of the same finger is used to reconstruct its shape from those images.

Function. Passively yields to objects arriving from any direction during grasping, which protects delicate and irregular items, and turns the same deformation into a real-time tactile and shape readout on land and underwater.

Mechanism. Compliance is concentrated in designed lattice members, so contact anywhere on the finger bends or indents it without active control and without needing a directional pre-set; the omnidirectionality comes from the periodic cell geometry rather than from soft material alone. Because the patterned lattice deforms visibly inside a transparent-ish body, the in-finger camera converts that deformation into a state estimate: the reported median error is 1.96 mm of overall body deformation, stated as 2.1% of finger length, and the estimate holds underwater where force-based tactile sensing degrades.

Scale: organism 90 to 95 mm; proposed brick 60 to 100 mm.

Other print evidence (not FDM):
- Soft robotic finger with a metamaterial structure built and benchmarked for the study (finger length about 93 mm inferred from the reported 1.96 mm / 2.1% pair); material and fabrication process not stated in the abstract, Guo 2023

References:
- Proprioceptive State Estimation for Amphibious Tactile Sensing (2023), arXiv:2312.09863

Notes. OVERLAP: flexure (monolithic compliant hinge, no source card) and the conforming-pads class - this card's printable content is a lattice finger that yields equally from every side, which a single-plane flexure hinge does not give; pad_plain and pad_pocket are pads, not whole fingers. The camera, illumination and estimator are outside the brick grammar and are not the mechanism - only the omnidirectional passive compliance is. print_scale_mm [60, 100] keeps the finger length near the source's ~93 mm so the 2.1%-of-length error target stays meaningful. CAUTION: everything here is from the abstract (no text_file for this hit), so material, durometer, lattice geometry and the transparent-body question are unverified; a TPU 95A lattice finger with an internal camera cavity is the obvious coupon, and the omnidirectionality claim is the part a coupon should test. The finger-length figure in bio_scale_mm is arithmetic from the reported error pair, not a quoted dimension.
