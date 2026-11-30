---
id: blk_dermal_papilla_pad_to_frame_interlock
name: Dermal papilla pad-to-frame interlock
organism: Mammalia palmar/plantar pad (Homo sapiens fingertip epidermal-dermal junction)
structure: 'In a grip pad the outer skin is never a flat laminate laid on the tissue
  below: the epidermis sends down pegs and the dermis sends up papillae so the two
  sides interdigitate, and septal columns stitch the lobules under the pad to the
  deep fascia. The printed coupons in this seed copy only the first feature, a shaped
  boundary between a soft and a stiff polymer.'
function: The interdigitated seam lets the pad carry large tangential loads while
  it is dragged across a surface without the gripping face shearing or peeling off
  the cushion beneath. It also spreads that shear over far more area than a flat joint
  would.
mechanism: 'Interlocking turns interface shear into bearing pressure on the flanks
  of the ridges, so failure needs wedge pull-out or material crushing instead of a
  crack running along one plane. Printed polymer boundaries rank the same way: mechanical
  interlocking was the strongest mono-material interface in both TPU and tough PLA,
  encapsulation gave the highest ultimate tensile strength across the dissimilar pair,
  and overlap and T-shape gave the more robust bonds (Dairabayeva 2023). The dual-grade
  PEBA work shows why the flat version fails: adhesion between a soft and a rigid
  printed grade came out close to the Z-direction strength of the soft grade alone
  (Schar 2022), so a soft TPU face bonded to a stiff frame by a plain boundary will
  peel at the layer, not at the interface.'
bio_scale_mm:
- 8.0
- 18.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- Tensile coupons with seven mono- and multi-material interface geometries (face-to-face,
  U, T, dovetail, encapsulation, mechanical interlock, overlap), TPU and tough PLA,
  Dairabayeva 2023
- Multi-material tensile bars joining soft Pebax Rnew 35R53 with rigid Pebax Rnew
  1100 in one print, PEBA filament, Schar 2022
- Dogbone tensile bars and 60 x 60 x 2 mm plates with two contour lines, polyether
  TPU Filaflex 70A, Bruere 2023
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: interface geometry family
  min: null
  max: null
  unit: null
  note: 'seven tested: face-to-face, U-shape, T-shape, dovetail, encapsulation, mechanical
    interlock, overlap; interlock best mono-material, encapsulation highest UTS multi-material
    (Dairabayeva 2023)'
- name: interlock feature width
  min: 0.4
  max: 1.2
  unit: mm
  note: source reports geometry families, not dimensions; my proposal of 1-3 bead
    widths at a 0.4 mm nozzle (nozzle size from Bruere 2023)
- name: nozzle diameter
  min: 0.4
  max: 0.4
  unit: mm
  note: sets the smallest printable interlock feature (Bruere 2023)
- name: contour (perimeter) lines on the soft phase
  min: 1
  max: 2
  unit: '-'
  note: two contour lines stopped raster delamination in TPU; without them the 90-degree
    raster lost about a third of its strength (Bruere 2023)
- name: soft phase Shore hardness
  min: 60.9
  max: 95
  unit: Shore A
  note: printed TPU 95A measured 60.9-74.6 HA (Lesmana 2025); 70A vs 95A filaments
    compared by Yunlu 2026
- name: soft-to-rigid modulus step
  min: 40
  max: 1160
  unit: MPa
  note: the two PEBA grades printed together (Schar 2022); a ~29x step in one job
- name: melt window of the two phases
  min: 132.83
  max: 187.57
  unit: degC
  note: DSC melting points of soft 35R53 and rigid 1100 (Schar 2022); check overlap
    before co-printing TPU with PETG, for which this seed gave no data
- name: inter-grade bond strength
  min: null
  max: null
  unit: null
  note: reported only as 'close to the Z-direction strength of the flexible grade'
    (Schar 2022); no number in the text I read
references:
- doi: 10.1108/rpj-07-2022-0221
  arxiv: null
  title: Investigation on the mechanical performance of mono-material vs multi-material
    interface geometries using fused filament fabrication
  year: 2023
  resolved: true
- doi: 10.3390/polym14235092
  arxiv: null
  title: Fused Filament Fabrication of Bio-Based Polyether-Block-Amide Polymers (PEBAX)
    and Their Related Properties
  year: 2022
  resolved: true
- doi: 10.1007/s40964-023-00418-7
  arxiv: null
  title: The influence of printing parameters on the mechanical properties of 3D printed
    TPU-based elastomers
  year: 2023
  resolved: true
- doi: 10.29137/ijerad.1855607
  arxiv: null
  title: Effect of Extruder Type, Shore Hardness, and Infill Ratio on the Mechanical
    Properties of FDM Manufactured TPU Parts
  year: 2026
  resolved: true
- doi: 10.21009/jkem.10.1.2
  arxiv: null
  title: Analysis of the Effect of Print Speed and Layer Height on the Hardness of
    TPU-95A Filament 3D-Printed Products
  year: 2025
  resolved: true
tags:
- grasp
- conform
- scrape
- wipe
confidence: 0.8
status: rejected
restricted: false
notes: 'Overlaps blk_dermal_papilla_interlocking_pad_skin (bricks.json:1384) and blk_fingertip_pulp_septal_compartment_pad
  / blk_human_finger_tri_layer_stiffness: those cards carry the biology, this one
  adds the printed evidence and the ranking of interface geometries, which no existing
  card has. The biological half is textbook framing, not sourced in this session;
  none of this seed''s ten hits is a biology paper, so bio_scale_mm (human fingertip
  pulp) is my own estimate and needs a real source before promotion. print_scale_mm
  20-60 mm is a pad insert for a cobot finger, chosen from the gripper''s needs, not
  from any printed size in these papers - their coupons are ASTM bars. The interface
  strength numbers are stated only as rankings in the abstract I read, so a template
  sweep has to re-measure them.'
provenance:
  query: TPU 95A mechanical properties fused filament fabrication
  seed: t024
  source: openalex
  worker: t024
  batch: 2
---

# Dermal papilla pad-to-frame interlock

Organism: Mammalia palmar/plantar pad (Homo sapiens fingertip epidermal-dermal junction).

Structure. In a grip pad the outer skin is never a flat laminate laid on the tissue below: the epidermis sends down pegs and the dermis sends up papillae so the two sides interdigitate, and septal columns stitch the lobules under the pad to the deep fascia. The printed coupons in this seed copy only the first feature, a shaped boundary between a soft and a stiff polymer.

Function. The interdigitated seam lets the pad carry large tangential loads while it is dragged across a surface without the gripping face shearing or peeling off the cushion beneath. It also spreads that shear over far more area than a flat joint would.

Mechanism. Interlocking turns interface shear into bearing pressure on the flanks of the ridges, so failure needs wedge pull-out or material crushing instead of a crack running along one plane. Printed polymer boundaries rank the same way: mechanical interlocking was the strongest mono-material interface in both TPU and tough PLA, encapsulation gave the highest ultimate tensile strength across the dissimilar pair, and overlap and T-shape gave the more robust bonds (Dairabayeva 2023). The dual-grade PEBA work shows why the flat version fails: adhesion between a soft and a rigid printed grade came out close to the Z-direction strength of the soft grade alone (Schar 2022), so a soft TPU face bonded to a stiff frame by a plain boundary will peel at the layer, not at the interface.

Scale: organism 8 to 18 mm; proposed brick 20 to 60 mm.

FDM evidence:
- Tensile coupons with seven mono- and multi-material interface geometries (face-to-face, U, T, dovetail, encapsulation, mechanical interlock, overlap), TPU and tough PLA, Dairabayeva 2023
- Multi-material tensile bars joining soft Pebax Rnew 35R53 with rigid Pebax Rnew 1100 in one print, PEBA filament, Schar 2022
- Dogbone tensile bars and 60 x 60 x 2 mm plates with two contour lines, polyether TPU Filaflex 70A, Bruere 2023

References:
- Investigation on the mechanical performance of mono-material vs multi-material interface geometries using fused filament fabrication (2023), doi:10.1108/rpj-07-2022-0221
- Fused Filament Fabrication of Bio-Based Polyether-Block-Amide Polymers (PEBAX) and Their Related Properties (2022), doi:10.3390/polym14235092
- The influence of printing parameters on the mechanical properties of 3D printed TPU-based elastomers (2023), doi:10.1007/s40964-023-00418-7
- Effect of Extruder Type, Shore Hardness, and Infill Ratio on the Mechanical Properties of FDM Manufactured TPU Parts (2026), doi:10.29137/ijerad.1855607
- Analysis of the Effect of Print Speed and Layer Height on the Hardness of TPU-95A Filament 3D-Printed Products (2025), doi:10.21009/jkem.10.1.2

Notes. Overlaps blk_dermal_papilla_interlocking_pad_skin (bricks.json:1384) and blk_fingertip_pulp_septal_compartment_pad / blk_human_finger_tri_layer_stiffness: those cards carry the biology, this one adds the printed evidence and the ranking of interface geometries, which no existing card has. The biological half is textbook framing, not sourced in this session; none of this seed's ten hits is a biology paper, so bio_scale_mm (human fingertip pulp) is my own estimate and needs a real source before promotion. print_scale_mm 20-60 mm is a pad insert for a cobot finger, chosen from the gripper's needs, not from any printed size in these papers - their coupons are ASTM bars. The interface strength numbers are stated only as rankings in the abstract I read, so a template sweep has to re-measure them.
