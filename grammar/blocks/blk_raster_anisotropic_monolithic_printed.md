---
id: blk_raster_anisotropic_monolithic_printed
name: Raster-anisotropic monolithic printed flexure hinge
organism: None reported (engineered monolithic printed hinge in a transradial prosthesis;
  the human hand is only the anthropomorphic template the CAD was customised from)
structure: A short thin neck in one continuous FDM-printed body that articulates a
  digit joint, printed together with the stiff segments it joins and the compliant
  parts of the same device. The source printed the whole prosthesis in PETG and TPU
  and names the hinge as the element that first gave way, but does not state the neck
  geometry or which parts used which filament.
function: It supplies the rotation and the self-return at a finger joint with no bearing,
  pin or assembly, while carrying the grasp load the tensioning mechanism puts into
  the cable. In the tested device the joint worked up to 6.5 kg of applied load before
  the hinge began to open up between deposited layers.
mechanism: 'Bending concentrates in the thin neck, so rotational stiffness is set
  mainly by neck thickness and out-of-plane width, and the printed part is softer
  and weaker across the deposit stack than in it: the finite-element model uses E_x
  = E_y = 2150 MPa in the print plane against E_z = 1620 MPa through it (ratio 0.75).
  A load path that peels the layers apart is therefore the design case, and it failed
  first: hinge micro-delamination at 6.5 kg preceded the internal return-spring break
  at 7.5 kg. Peak static von Mises stress of 45.0 MPa sat just under the 47 to 60
  MPa PETG yield band, whereas transient impact reached 53.8 MPa, above the low end
  of that band, so the compliant hinge is the element to size against the impact case.'
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- Transradial prosthesis prototypes including the hinge that was load-tested, PETG
  and TPU, FDM (fused deposition modelling), Valdes-Cienfuegos 2026
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: in_plane_modulus_Ex_Ey
  min: 2150
  max: 2150
  unit: MPa
  note: transversely isotropic value used in the paper's FEA for the printed body
- name: through_stack_modulus_Ez
  min: 1620
  max: 1620
  unit: MPa
  note: through-the-layers modulus, 25% below the in-plane value in the same model
- name: modulus_anisotropy_ratio_Ez_over_Ex
  min: 0.75
  max: 0.75
  unit: ratio
  note: derived from the two FEA moduli above; the number to respect when the hinge
    neck is loaded across the layer bonds
- name: petg_yield_strength
  min: 47
  max: 60
  unit: MPa
  note: band the paper checks the part against
- name: static_peak_von_mises
  min: 45.0
  max: 45.0
  unit: MPa
  note: safe static case, margin only 1.04 to 1.33 on yield
- name: transient_impact_von_mises
  min: 53.8
  max: 53.8
  unit: MPa
  note: impact case; crosses the lower bound of the PETG yield band
- name: hinge_delamination_onset_load
  min: 6.5
  max: 6.5
  unit: kg applied
  note: first observed damage in the printed hinge; device ultimate failure followed
    at 7.5 kg when the return spring snapped
- name: neck_thickness
  min: 0.4
  max: 3.0
  unit: mm
  note: PROPOSED, not from the source, which gives no hinge dimensions; keep the neck
    above a few deposited layers so it is not a single-bead line
references:
- doi: 10.3390/biomechanics6040094
  arxiv: null
  title: Biomechanical Design, Additive Manufacturing, and Proof-of-Concept Evaluation
    of a 3D-Printed Transradial Prosthesis with a Manual Ratchet-Type Locking Mechanism
  year: 2026
  resolved: true
tags:
- conform
- stiffen
- grasp
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: same geometry family as blk_corner_fillet_compliant_flexure_hinge,
  blk_densely_spaced_multi_notch_flexure_hinge, blk_hinge_type_choice_in_a_compliant_finger
  and the flexure brick (registry biology ''none (compliant-mechanism hinge)''), and
  it would be the joint inside dxl_joint and return_strip (the hinge doubles as the
  return element). WHAT IT ADDS: those batch-1 flexure cards had no printed reference
  at all (blk_corner_fillet... carries an empty fdm_evidence list and proposed-only
  parameters); this one is a resolved FDM PETG/TPU build with quantified print-direction
  stiffness anisotropy, a stress-versus-yield margin, and the measured interlayer-delamination
  onset load - exactly the TPU/PETG fatigue-and-stiffness evidence gap 5 of brief-02
  asks for. It is a merge/evidence reference for the existing flexure brick, not a
  new brick. LIMITS: abstract only, no text_file, so no layer height, raster angle,
  infill, print temperature or cycle count for the hinge is known; the anisotropy
  is the paper''s FEA input, not a measured printed coupon, and the paper never states
  the hinge filament. bio_scale_mm [40, 90] is the human-digit template scale of the
  prosthesis, not an organism measurement (the source gives no linear dimensions);
  print_scale_mm [20, 60] is my proposal for a finger-segment hinge brick inside the
  library''s 5-150 mm band. Confidence 0.7 rather than higher because the one printed
  hinge tested here delaminated at moderate load; the brick is printable and functional,
  its life is the open question. No living-hinge cyclic fatigue data in this hit (that
  was batch-1 seed s208 territory).'
provenance:
  query: thermoplastic polyurethane flexure hinge cyclic fatigue FDM
  seed: t016
  source: s2
  worker: t016
  batch: 2
---

# Raster-anisotropic monolithic printed flexure hinge

Organism: None reported (engineered monolithic printed hinge in a transradial prosthesis; the human hand is only the anthropomorphic template the CAD was customised from).

Structure. A short thin neck in one continuous FDM-printed body that articulates a digit joint, printed together with the stiff segments it joins and the compliant parts of the same device. The source printed the whole prosthesis in PETG and TPU and names the hinge as the element that first gave way, but does not state the neck geometry or which parts used which filament.

Function. It supplies the rotation and the self-return at a finger joint with no bearing, pin or assembly, while carrying the grasp load the tensioning mechanism puts into the cable. In the tested device the joint worked up to 6.5 kg of applied load before the hinge began to open up between deposited layers.

Mechanism. Bending concentrates in the thin neck, so rotational stiffness is set mainly by neck thickness and out-of-plane width, and the printed part is softer and weaker across the deposit stack than in it: the finite-element model uses E_x = E_y = 2150 MPa in the print plane against E_z = 1620 MPa through it (ratio 0.75). A load path that peels the layers apart is therefore the design case, and it failed first: hinge micro-delamination at 6.5 kg preceded the internal return-spring break at 7.5 kg. Peak static von Mises stress of 45.0 MPa sat just under the 47 to 60 MPa PETG yield band, whereas transient impact reached 53.8 MPa, above the low end of that band, so the compliant hinge is the element to size against the impact case.

Scale: organism 40 to 90 mm; proposed brick 20 to 60 mm.

FDM evidence:
- Transradial prosthesis prototypes including the hinge that was load-tested, PETG and TPU, FDM (fused deposition modelling), Valdes-Cienfuegos 2026

References:
- Biomechanical Design, Additive Manufacturing, and Proof-of-Concept Evaluation of a 3D-Printed Transradial Prosthesis with a Manual Ratchet-Type Locking Mechanism (2026), doi:10.3390/biomechanics6040094

Notes. OVERLAP: same geometry family as blk_corner_fillet_compliant_flexure_hinge, blk_densely_spaced_multi_notch_flexure_hinge, blk_hinge_type_choice_in_a_compliant_finger and the flexure brick (registry biology 'none (compliant-mechanism hinge)'), and it would be the joint inside dxl_joint and return_strip (the hinge doubles as the return element). WHAT IT ADDS: those batch-1 flexure cards had no printed reference at all (blk_corner_fillet... carries an empty fdm_evidence list and proposed-only parameters); this one is a resolved FDM PETG/TPU build with quantified print-direction stiffness anisotropy, a stress-versus-yield margin, and the measured interlayer-delamination onset load - exactly the TPU/PETG fatigue-and-stiffness evidence gap 5 of brief-02 asks for. It is a merge/evidence reference for the existing flexure brick, not a new brick. LIMITS: abstract only, no text_file, so no layer height, raster angle, infill, print temperature or cycle count for the hinge is known; the anisotropy is the paper's FEA input, not a measured printed coupon, and the paper never states the hinge filament. bio_scale_mm [40, 90] is the human-digit template scale of the prosthesis, not an organism measurement (the source gives no linear dimensions); print_scale_mm [20, 60] is my proposal for a finger-segment hinge brick inside the library's 5-150 mm band. Confidence 0.7 rather than higher because the one printed hinge tested here delaminated at moderate load; the brick is printable and functional, its life is the open question. No living-hinge cyclic fatigue data in this hit (that was batch-1 seed s208 territory).
