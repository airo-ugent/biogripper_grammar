---
id: blk_curved_printed_blade_with_instrument
name: Curved printed blade with instrument bores
organism: Homo sapiens (upper-airway curvature that denies a straight line of sight;
  the tool is shaped to that non-linear anatomy)
structure: A slim curved beam carrying a larger rounded spine rib along its underside
  and two smaller support ribs along the sides, fused to an integral handle with finger
  grips. A non-circular sleeve bore runs the blade to hold a scope against rotation
  and a cutaway on one side leaves a lane for a second instrument; the sMAC variant
  has three such channels.
function: Lets the user reach and work at a target that cannot be seen along a straight
  line while passing two instruments to it; in the donor and simulator study all eleven
  users could visualise, reach and manipulate the landmarks and place bimanual instruments
  for an incision. For a gripper this is a printed curved link that carries an instrument
  or a media feed around a concave surface.
mechanism: The profile moves material to the top and bottom of the curve where bending
  stress peaks, while the offset channel keeps the second instrument clear of the
  leading edge. Failure concentrated at the sleeve cutaway, where the wall is thinnest,
  so that section is the design limit. The part was FDM-printed on its side with the
  cutaway facing up and removable supports, and the authors warn that layer-by-layer
  anisotropy drops the yield strength below the isotropic finite-element prediction.
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence:
- Five curved blade-and-handle laryngoscope designs and the combined final design
  FDM-printed as plastic prototypes, with PETG taken as the printing material (E =
  2.2 GPa, yield 47.9 MPa, tensile 53 MPa, density 1290 kg/m3); the final print's
  filament is not separately named (Huysamen et al. 2020)
other_print_evidence:
- Curved laryngoscope prototype with three integrated working channels, described
  only as a 3D-printed prototype; process and material not stated in the abstract
  (Kienle et al. 2023)
- Open-source online laryngoscope designs printed by users with no published manufacturing
  parameters, and a metal-printed hyper-angulated blade, both cited as cautionary
  (Huysamen et al. 2020)
actuation:
- passive
- host_jaw
parameters:
- name: applied tip load
  min: 41
  max: 100
  unit: N
  note: reported peak forces of 41 N, 66 N and 84 N; the FEA worst case was 100 N
- name: theoretical peak force
  min: 96
  max: 165
  unit: N
  note: range over the five designs at the modelled limit
- name: tip displacement at 100 N
  min: 11.6
  max: 27.5
  unit: mm
  note: design 2 stiffest at 11.6 mm on 102 g, design 4 softest at 27.5 mm
- name: factor of safety
  min: 0.96
  max: 1.7
  unit: null
  note: isotropic PETG assumption; two designs only just passed, so real FDM margin
    is smaller
- name: instrument channels
  min: 1
  max: 3
  unit: channels
  note: one imaging plus two instrumentation in the sMAC design
- name: anti-rotation bore section
  min: null
  max: null
  unit: null
  note: triangular, twin-ribbed or square-ribbed sleeve that stops the inserted scope
    or tool turning; no dimension reported
- name: print orientation
  min: null
  max: null
  unit: null
  note: on its side, channel cutaway facing up, removable supports
- name: wall thickness at cutaway
  min: null
  max: null
  unit: mm
  note: thinnest wall and peak-stress site; nominal value not reported
references:
- doi: 10.7166/31-3-2446
  arxiv: null
  title: 3D PRINTED LARYNGOSCOPE FOR ENDOTRACHEAL INTUBATION
  year: 2020
  resolved: true
- doi: 10.3389/fsurg.2023.906151
  arxiv: null
  title: A novel 3D-printed laryngoscope with integrated working channels for laryngeal
    surgery
  year: 2023
  resolved: true
tags:
- reach
- conform
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'OUTSIDE THIS SEED''S CLASS (bristles/hooks/scrapers): closest to ''TPU and
  PETG compliant elements'' and to the cleaning brief of carrying an instrument into
  a hard-to-reach spot. Overlaps blk_constant_lumen_instrument_bore_through_taper,
  blk_parallel_carpal_shell_with_hollow_bore and blk_graded_taper_probe_curling_to_log_spiral.
  Value added: it is one of very few hits here with FDM stated verbatim, and it gives
  a load-bearing evidence chain for a printed PETG curved link - 41-84 N real operating
  loads, 100 N design load, 11.6-27.5 mm tip deflection, and the two design lessons
  that a bore cutaway is the failure site and that printed anisotropy invalidates
  the isotropic safety factor. Not bio-inspired in the source (organism is the anatomy
  the tool follows), so it is a weak ''bio'' card. bio_scale_mm is my estimate of
  the airway curve it follows - the sources give no anatomical dimension; print_scale_mm
  [60,150] is derived from the printed parts themselves (79-156 g, 79-121 cm3), i.e.
  a slim curved member in the 0.1-0.15 m range, which sits at the top of the brick
  size band.'
provenance:
  query: spine gripper 3D printed
  seed: p018
  source: openalex
  worker: p018
  batch: 3
---

# Curved printed blade with instrument bores

Organism: Homo sapiens (upper-airway curvature that denies a straight line of sight; the tool is shaped to that non-linear anatomy).

Structure. A slim curved beam carrying a larger rounded spine rib along its underside and two smaller support ribs along the sides, fused to an integral handle with finger grips. A non-circular sleeve bore runs the blade to hold a scope against rotation and a cutaway on one side leaves a lane for a second instrument; the sMAC variant has three such channels.

Function. Lets the user reach and work at a target that cannot be seen along a straight line while passing two instruments to it; in the donor and simulator study all eleven users could visualise, reach and manipulate the landmarks and place bimanual instruments for an incision. For a gripper this is a printed curved link that carries an instrument or a media feed around a concave surface.

Mechanism. The profile moves material to the top and bottom of the curve where bending stress peaks, while the offset channel keeps the second instrument clear of the leading edge. Failure concentrated at the sleeve cutaway, where the wall is thinnest, so that section is the design limit. The part was FDM-printed on its side with the cutaway facing up and removable supports, and the authors warn that layer-by-layer anisotropy drops the yield strength below the isotropic finite-element prediction.

Scale: organism 40 to 90 mm; proposed brick 60 to 150 mm.

FDM evidence:
- Five curved blade-and-handle laryngoscope designs and the combined final design FDM-printed as plastic prototypes, with PETG taken as the printing material (E = 2.2 GPa, yield 47.9 MPa, tensile 53 MPa, density 1290 kg/m3); the final print's filament is not separately named (Huysamen et al. 2020)

Other print evidence (not FDM):
- Curved laryngoscope prototype with three integrated working channels, described only as a 3D-printed prototype; process and material not stated in the abstract (Kienle et al. 2023)
- Open-source online laryngoscope designs printed by users with no published manufacturing parameters, and a metal-printed hyper-angulated blade, both cited as cautionary (Huysamen et al. 2020)

References:
- 3D PRINTED LARYNGOSCOPE FOR ENDOTRACHEAL INTUBATION (2020), doi:10.7166/31-3-2446
- A novel 3D-printed laryngoscope with integrated working channels for laryngeal surgery (2023), doi:10.3389/fsurg.2023.906151

Notes. OUTSIDE THIS SEED'S CLASS (bristles/hooks/scrapers): closest to 'TPU and PETG compliant elements' and to the cleaning brief of carrying an instrument into a hard-to-reach spot. Overlaps blk_constant_lumen_instrument_bore_through_taper, blk_parallel_carpal_shell_with_hollow_bore and blk_graded_taper_probe_curling_to_log_spiral. Value added: it is one of very few hits here with FDM stated verbatim, and it gives a load-bearing evidence chain for a printed PETG curved link - 41-84 N real operating loads, 100 N design load, 11.6-27.5 mm tip deflection, and the two design lessons that a bore cutaway is the failure site and that printed anisotropy invalidates the isotropic safety factor. Not bio-inspired in the source (organism is the anatomy the tool follows), so it is a weak 'bio' card. bio_scale_mm is my estimate of the airway curve it follows - the sources give no anatomical dimension; print_scale_mm [60,150] is derived from the printed parts themselves (79-156 g, 79-121 cm3), i.e. a slim curved member in the 0.1-0.15 m range, which sits at the top of the brick size band.
