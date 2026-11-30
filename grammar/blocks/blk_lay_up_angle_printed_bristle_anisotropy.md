---
id: blk_lay_up_angle_printed_bristle_anisotropy
name: Lay-up angle printed bristle anisotropy
organism: 'None in sources (process card: printed columns and fibre-filled polymer,
  no organism)'
structure: The deposited lay-up of a printed column - here a 25.4 mm diameter x 50.8
  mm long body built at 0 degrees, 45 degrees or 90 degrees to the load axis in 100
  um steps, i.e. the stack of roads that runs up a printed bristle's length and the
  boundaries between them.
function: Nothing for an animal; it answers what a bristle's own print direction does
  to its stiffness, and how far a fibre-filled filament can be trusted to behave as
  designed. For a gripper it decides whether a bristle bends along its roads or peels
  apart between them, and whether a PETG-CF scraper is stiffer than the template assumes.
mechanism: In a photocured resin the compressive stiffness stayed at roughly 4 GPa
  and the P-wave velocity at 2555-2580 m/s for all three lay-up angles, so a uniformly
  cured print is near-isotropic under compression and angle cost shows up elsewhere,
  in tension and bending between roads. In a glass-fibre-filled printed polymer the
  measured stiffness departed strongly from what the tomographically measured fibre
  orientation, length and diameter distributions predicted, while the injection-moulded
  version of the same material matched the prediction; the authors attribute the gap
  to the matrix, i.e. to the road interfaces the print leaves behind. The design consequence
  for a 5-150 mm bristle is that fill fraction and fibre content do not set bristle
  stiffness predictably - the template needs a printed-and-measured stiffness per
  diameter, not a handbook modulus.
bio_scale_mm:
- 25.4
- 50.8
print_scale_mm:
- 25.4
- 50.8
fdm_evidence: []
other_print_evidence:
- photopolymer resin cylinders 25.4 mm diameter x 50.8 mm printed at 0/45/90 degrees
  lay-up, 100 um resolution on a Formlabs 3B+ (SLA), Ifrene 2024
- glass-fibre-reinforced polypropylene printed specimens, process family not stated
  in the abstract (referred to only as '3D printed'), Lienhard 2023
actuation:
- passive
parameters:
- name: lay-up angle to load axis
  min: 0
  max: 90
  unit: deg
  note: the three tested angles in the SLA study
- name: layer resolution
  min: 0.1
  max: 0.1
  unit: mm
  note: 100 um, Formlabs 3B+
- name: specimen diameter
  min: 25.4
  max: 25.4
  unit: mm
  note: 1 inch; far coarser than a bristle - carried as the scale at which the angle
    result was measured
- name: specimen length
  min: 50.8
  max: 50.8
  unit: mm
  note: 2 inches
- name: stiffness across lay-up angles
  min: 4.0
  max: 4.0
  unit: GPa
  note: reported as approximately 4 GPa and similar for all three angles in compression
- name: compressional wave velocity
  min: 2555
  max: 2580
  unit: m/s
  note: at zero confining pressure; the narrow spread is the isotropy evidence
- name: prediction error for fibre-filled prints
  min: null
  max: null
  unit: null
  note: the source gives no number, only that measured stiffness of the printed GF-PP
    differed strongly from the microstructure-based prediction while the moulded one
    agreed
references:
- doi: 10.56952/arma-2024-1073
  arxiv: null
  title: 'Investigating Mechanical and Acoustic Properties of 3D Printed Materials:
    A Focus on Printing Orientation'
  year: 2024
  resolved: true
- doi: 10.1111/str.12463
  arxiv: null
  title: Microstructural characterisation of 3D printed and injection‐moulded glass
    fibre‐reinforced polypropylene by image analysis, simulation and experimental
    methods
  year: 2023
  resolved: true
tags:
- brush
- scrape
- wipe
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'This is not a bio-block at all; it is a template-integrity card and should
  be judged as documentation against pad_bristle and pad_plain rather than promoted.
  Nearest existing neighbours: blk_infill_graded_tpu_friction_face and blk_thin_wall_pla_bristle_beats_soft_resin
  (both already exploit the fact that print internals set face behaviour), plus the
  process caution for any PETG-CF or PA-CF scraper brick. FAILS THE CLASS RULE: no
  FDM evidence - the only orientation study here is SLA resin, and the fibre-filled
  print does not name its process. Both scales are the printed specimen''s own size
  (25.4 x 50.8 mm), not an organism''s, because there is none. Two caveats a reader
  must not lose: (i) the resin null result is for compression of a squat cylinder,
  not bending of a slender bristle, so it does not transfer to a cantilever brush;
  (ii) an FDM TPU/PETG bristle is weak in exactly the inter-road direction the resin
  specimen did not show, so perpendicularly laid bristles should be assumed to delaminate
  first until measured.'
provenance:
  query: printed cantilever bristle stiffness length diameter
  seed: p029
  source: s2
  worker: p029
  batch: 3
---

# Lay-up angle printed bristle anisotropy

Organism: None in sources (process card: printed columns and fibre-filled polymer, no organism).

Structure. The deposited lay-up of a printed column - here a 25.4 mm diameter x 50.8 mm long body built at 0 degrees, 45 degrees or 90 degrees to the load axis in 100 um steps, i.e. the stack of roads that runs up a printed bristle's length and the boundaries between them.

Function. Nothing for an animal; it answers what a bristle's own print direction does to its stiffness, and how far a fibre-filled filament can be trusted to behave as designed. For a gripper it decides whether a bristle bends along its roads or peels apart between them, and whether a PETG-CF scraper is stiffer than the template assumes.

Mechanism. In a photocured resin the compressive stiffness stayed at roughly 4 GPa and the P-wave velocity at 2555-2580 m/s for all three lay-up angles, so a uniformly cured print is near-isotropic under compression and angle cost shows up elsewhere, in tension and bending between roads. In a glass-fibre-filled printed polymer the measured stiffness departed strongly from what the tomographically measured fibre orientation, length and diameter distributions predicted, while the injection-moulded version of the same material matched the prediction; the authors attribute the gap to the matrix, i.e. to the road interfaces the print leaves behind. The design consequence for a 5-150 mm bristle is that fill fraction and fibre content do not set bristle stiffness predictably - the template needs a printed-and-measured stiffness per diameter, not a handbook modulus.

Scale: organism 25.4 to 50.8 mm; proposed brick 25.4 to 50.8 mm.

Other print evidence (not FDM):
- photopolymer resin cylinders 25.4 mm diameter x 50.8 mm printed at 0/45/90 degrees lay-up, 100 um resolution on a Formlabs 3B+ (SLA), Ifrene 2024
- glass-fibre-reinforced polypropylene printed specimens, process family not stated in the abstract (referred to only as '3D printed'), Lienhard 2023

References:
- Investigating Mechanical and Acoustic Properties of 3D Printed Materials: A Focus on Printing Orientation (2024), doi:10.56952/arma-2024-1073
- Microstructural characterisation of 3D printed and injection‐moulded glass fibre‐reinforced polypropylene by image analysis, simulation and experimental methods (2023), doi:10.1111/str.12463

Notes. This is not a bio-block at all; it is a template-integrity card and should be judged as documentation against pad_bristle and pad_plain rather than promoted. Nearest existing neighbours: blk_infill_graded_tpu_friction_face and blk_thin_wall_pla_bristle_beats_soft_resin (both already exploit the fact that print internals set face behaviour), plus the process caution for any PETG-CF or PA-CF scraper brick. FAILS THE CLASS RULE: no FDM evidence - the only orientation study here is SLA resin, and the fibre-filled print does not name its process. Both scales are the printed specimen's own size (25.4 x 50.8 mm), not an organism's, because there is none. Two caveats a reader must not lose: (i) the resin null result is for compression of a squat cylinder, not bending of a slender bristle, so it does not transfer to a cantilever brush; (ii) an FDM TPU/PETG bristle is weak in exactly the inter-road direction the resin specimen did not show, so perpendicularly laid bristles should be assumed to delaminate first until measured.
