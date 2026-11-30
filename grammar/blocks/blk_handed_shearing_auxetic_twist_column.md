---
id: blk_handed_shearing_auxetic_twist_column
name: Handed shearing auxetic twist column
organism: Octopoda / hydrostatic limb with crossed helical muscle layers (analogy;
  the source is metamaterial engineering)
structure: One or three short cylinders of helically arranged, opposed-hand structural
  members that change shape by shear, coupled to a motor so that axial shortening
  and twist about the cylinder axis appear together; two such cylinders form a flexion/extension
  plus pronation/supination wrist, three drive an output platform.
function: Produces wrist-scale bend and twist with no rigid joint, bearings or gear
  train, and keeps deforming under accidental off-axis load instead of transmitting
  it. In the animal analogy the crossed helical muscle layers of a hydrostatic limb
  do the same coupling of bend and twist without a joint at all.
mechanism: 'Loading the lattice shears the helical cells, so rotation and axial displacement
  are kinematically coupled and the column springs back elastically when unloaded.
  A transformed lever pattern with a tailored lever angle gives bidirectional load
  capability in a compact dual-cylinder layout and a nearly linear torque-angle response
  (R-squared up to 0.99). Number, position and driving combination of the cylinders
  decide which motion appears: four cylinders bent but could not twist because of
  cylinder interaction and an unwanted shortening mode, so three was the working layout.'
bio_scale_mm:
- 38.0
- 50.0
print_scale_mm:
- 45.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Dual-HSA compliant wrist cylinders fabricated by mould casting, elastomer unspecified
  and mould process not stated in the abstract, Zhang 2026
actuation:
- servo
- passive
parameters:
- name: flexion/extension range
  min: 28
  max: 50
  unit: deg
  note: about 49.6 deg for the dual-HSA module; +/-28 deg for the three-cylinder platform
- name: pronation/supination range
  min: 19
  max: 72
  unit: deg
  note: about 72.3 deg for the dual-HSA module; +/-19 deg for the three-cylinder platform
- name: radial/ulnar deviation range
  min: 0
  max: 28
  unit: deg
  note: only the three-cylinder platform gives deviation (+/-28 deg); the dual-HSA
    module is two-DoF
- name: drive torque
  min: 3.5
  max: 4.5
  unit: N*m
  note: about 4.1 N*m to actuate the optimised dual-HSA design
- name: sustained off-axis load torque
  min: 5.8
  max: 6.5
  unit: N*m
  note: over 5.8 N*m load capability with near-linear torque-angle behaviour
- name: cylinders per module
  min: 3
  max: 4
  unit: count
  note: four gave bending but constrained twist and added a shortening mode; three
    was selected
- name: lever angle of the shear pattern
  min: null
  max: null
  unit: deg
  note: the tailored variable for bidirectional load capability; value not in the
    abstract
- name: cell wall thickness
  min: null
  max: null
  unit: mm
  note: not reported; governs whether an FDM print of the lattice can carry the N*m
    figures above
references:
- doi: 10.1109/tmech.2026.3691678
  arxiv: null
  title: Design and Evaluation of a Dual-HSA Compliant Wrist Module for Prosthetic
    Applications
  year: 2026
  resolved: true
- doi: 10.1109/aim65483.2026.11658195
  arxiv: null
  title: An HSA Cylinder Platform for Three DoF Prosthetic Wrist Motion
  year: 2026
  resolved: true
tags:
- conform
- reach
- grasp
confidence: 0.4
status: verified
restricted: false
notes: 'Sizing: neither source gives organism or module dimensions (both are described
  only as compact), so bio 38-50 mm is the anthropometric wrist envelope from Cappello
  2023, and the octopus framing is my explicit analogy for the bend-twist coupling
  of crossed helical fibres, not a claim made by the papers. Print 45-80 mm as a wrist
  column between an iso50-class flange and the palm hub. Overlap: log_spiral and taper
  already cover the hydrostat-arm idea; this card contributes a discrete twist-compliant
  column (a motor-driven alternative or shock-softening layer for dxl_wrist) plus
  the usable layout rule that four cylinders cannot twist and three can. Evidence:
  fabricated by mould casting, so it sits in other_print_evidence with the mould process
  unstated - no FDM claim is possible from these abstracts. Doubt driving the 0.4:
  a printed PETG/TPU cell stack will not reproduce the cast elastomer''s near-linear
  shear response, and 4.1 N*m drive with over 5.8 N*m off-axis load is a lot for thin
  printed walls at 45-80 mm, so the mechanism is likely printable while the performance
  is not.'
provenance:
  query: prosthetic wrist flexion passive compliant
  seed: s154
  source: s2
  worker: s154
  batch: 1
---

# Handed shearing auxetic twist column

Organism: Octopoda / hydrostatic limb with crossed helical muscle layers (analogy; the source is metamaterial engineering).

Structure. One or three short cylinders of helically arranged, opposed-hand structural members that change shape by shear, coupled to a motor so that axial shortening and twist about the cylinder axis appear together; two such cylinders form a flexion/extension plus pronation/supination wrist, three drive an output platform.

Function. Produces wrist-scale bend and twist with no rigid joint, bearings or gear train, and keeps deforming under accidental off-axis load instead of transmitting it. In the animal analogy the crossed helical muscle layers of a hydrostatic limb do the same coupling of bend and twist without a joint at all.

Mechanism. Loading the lattice shears the helical cells, so rotation and axial displacement are kinematically coupled and the column springs back elastically when unloaded. A transformed lever pattern with a tailored lever angle gives bidirectional load capability in a compact dual-cylinder layout and a nearly linear torque-angle response (R-squared up to 0.99). Number, position and driving combination of the cylinders decide which motion appears: four cylinders bent but could not twist because of cylinder interaction and an unwanted shortening mode, so three was the working layout.

Scale: organism 38 to 50 mm; proposed brick 45 to 80 mm.

Other print evidence (not FDM):
- Dual-HSA compliant wrist cylinders fabricated by mould casting, elastomer unspecified and mould process not stated in the abstract, Zhang 2026

References:
- Design and Evaluation of a Dual-HSA Compliant Wrist Module for Prosthetic Applications (2026), doi:10.1109/tmech.2026.3691678
- An HSA Cylinder Platform for Three DoF Prosthetic Wrist Motion (2026), doi:10.1109/aim65483.2026.11658195

Notes. Sizing: neither source gives organism or module dimensions (both are described only as compact), so bio 38-50 mm is the anthropometric wrist envelope from Cappello 2023, and the octopus framing is my explicit analogy for the bend-twist coupling of crossed helical fibres, not a claim made by the papers. Print 45-80 mm as a wrist column between an iso50-class flange and the palm hub. Overlap: log_spiral and taper already cover the hydrostat-arm idea; this card contributes a discrete twist-compliant column (a motor-driven alternative or shock-softening layer for dxl_wrist) plus the usable layout rule that four cylinders cannot twist and three can. Evidence: fabricated by mould casting, so it sits in other_print_evidence with the mould process unstated - no FDM claim is possible from these abstracts. Doubt driving the 0.4: a printed PETG/TPU cell stack will not reproduce the cast elastomer's near-linear shear response, and 4.1 N*m drive with over 5.8 N*m off-axis load is a lot for thin printed walls at 45-80 mm, so the mechanism is likely printable while the performance is not.
