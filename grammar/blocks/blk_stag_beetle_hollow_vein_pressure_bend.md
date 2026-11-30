---
id: blk_stag_beetle_hollow_vein_pressure_bend
name: Stag beetle hollow vein pressure bend
organism: Dorcus titanus platymelus (stag beetle, Lucanidae), the hollow veins of
  the hind wing
structure: 'The foldable hind wing is carried on hollow veins whose walls mix two
  proteins in different proportions on the two faces: sclerotin-rich and stiff on
  one side, resilin-rich and compliant on the other.'
function: Pressurising the vein during wing unfolding makes it bend in a fixed, repeatable
  direction, driving the folding and unfolding sequence of a large thin wing inside
  a hard cover.
mechanism: 'Internal pressure inflates the compliant wall side more than the stiff
  side, so the pressurised vein curves toward the less stiff face and the wall asymmetry,
  not a guide, sets the bend direction. The technical transfer is an elastomer-GFRP
  hybrid laminate: a pneumatic cushion sandwiched between an upper and a lower laminate
  whose stiffness ratio is set by glass-fibre ply count, sealed with a TPU film, which
  rotates toward the softer laminate. A stiffness gradient from a flexible hinge zone
  to stiffer zones carries the same principle into the flexafold demonstrator.'
bio_scale_mm:
- 25.0
- 50.0
print_scale_mm:
- 45.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- hydraulic
- passive
parameters:
- name: rib_length_mm
  min: 45
  max: 100
  unit: mm
  note: proposed finger-segment scale; the source element is 500 mm long
- name: hinge_width_mm
  min: 20
  max: 100
  unit: mm
  note: source tested a 100 mm hinge on a 500 x 300 mm element; larger hinge width
    gives a larger bending angle
- name: chamber_thickness_mm
  min: 2
  max: 10
  unit: mm
  note: elastomer cushion between the laminates; no value in the excerpt read
- name: stiff_side_plies
  min: 2
  max: 4
  unit: plies
  note: source example laminate TPU/ET222 4 / HHZ99 2 / ET222 2 / TPU
- name: soft_side_plies
  min: 0
  max: 2
  unit: plies
  note: the asymmetry that fixes the bend direction
- name: fibre_orientation_deg
  min: 30
  max: 60
  unit: deg
  note: source uses plus-minus 45 degrees in the ET222 layers
references:
- doi: 10.3390/biomimetics6030043
  arxiv: null
  title: Deformation Behavior of Elastomer-Glass Fiber-Reinforced Plastics in Dependence
    of Pneumatic Actuation
  year: 2021
  resolved: true
tags:
- conform
- wipe
- stiffen
confidence: 0.5
status: verified
restricted: false
notes: 'Values from doi 10.3390/biomimetics6030043: E 16,628.61 MPa for GFRP ET222
  (tensile 546.50 MPa), 15.98 MPa for elastomer HHZ99, 126.43 MPa for the TPU film,
  Poisson 0.20/0.30/0.35; bending angle increases with hinge width and decreases with
  stiffness and is unaffected by flap stiffness; maximal pressure bounded by interlaminar
  adhesion strength, number not in the excerpt. Evidence lists are empty on purpose:
  the TPU is a laminated sealing film, not filament, and nothing is printed. No biological
  vein dimension is reported; 25-50 mm is my own estimate for a lucanid hind wing.
  Use for the brick: a pressurised bending rib that presses a wiping face onto a concave
  surface and stiffens once the chamber is equalised. Overlap: flexure, since there
  is no cut flexure here and curvature comes from the embedded chamber, and pad_core,
  since both are stiffness-graded soft structures. Main risk is the source''s own:
  bonding a printed TPU bladder to a PETG skin fails in shear, so the print must carry
  the pressure through monolithic multi-material seams rather than glue.'
provenance:
  query: Flectofin Strelitzia hinge-less
  seed: c003
  source: openalex
  worker: c003
  batch: 4
---

# Stag beetle hollow vein pressure bend

Organism: Dorcus titanus platymelus (stag beetle, Lucanidae), the hollow veins of the hind wing.

Structure. The foldable hind wing is carried on hollow veins whose walls mix two proteins in different proportions on the two faces: sclerotin-rich and stiff on one side, resilin-rich and compliant on the other.

Function. Pressurising the vein during wing unfolding makes it bend in a fixed, repeatable direction, driving the folding and unfolding sequence of a large thin wing inside a hard cover.

Mechanism. Internal pressure inflates the compliant wall side more than the stiff side, so the pressurised vein curves toward the less stiff face and the wall asymmetry, not a guide, sets the bend direction. The technical transfer is an elastomer-GFRP hybrid laminate: a pneumatic cushion sandwiched between an upper and a lower laminate whose stiffness ratio is set by glass-fibre ply count, sealed with a TPU film, which rotates toward the softer laminate. A stiffness gradient from a flexible hinge zone to stiffer zones carries the same principle into the flexafold demonstrator.

Scale: organism 25 to 50 mm; proposed brick 45 to 100 mm.

References:
- Deformation Behavior of Elastomer-Glass Fiber-Reinforced Plastics in Dependence of Pneumatic Actuation (2021), doi:10.3390/biomimetics6030043

Notes. Values from doi 10.3390/biomimetics6030043: E 16,628.61 MPa for GFRP ET222 (tensile 546.50 MPa), 15.98 MPa for elastomer HHZ99, 126.43 MPa for the TPU film, Poisson 0.20/0.30/0.35; bending angle increases with hinge width and decreases with stiffness and is unaffected by flap stiffness; maximal pressure bounded by interlaminar adhesion strength, number not in the excerpt. Evidence lists are empty on purpose: the TPU is a laminated sealing film, not filament, and nothing is printed. No biological vein dimension is reported; 25-50 mm is my own estimate for a lucanid hind wing. Use for the brick: a pressurised bending rib that presses a wiping face onto a concave surface and stiffens once the chamber is equalised. Overlap: flexure, since there is no cut flexure here and curvature comes from the embedded chamber, and pad_core, since both are stiffness-graded soft structures. Main risk is the source's own: bonding a printed TPU bladder to a PETG skin fails in shear, so the print must carry the pressure through monolithic multi-material seams rather than glue.
