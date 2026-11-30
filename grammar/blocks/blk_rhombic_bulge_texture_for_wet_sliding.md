---
id: blk_rhombic_bulge_texture_for_wet_sliding
name: Rhombic bulge texture for wet sliding contact
organism: none - textured TPU face of a water-lubricated sliding contact, read as
  a wet wiping or squeegee face
structure: Arrays of printed rhombic bulges 0.5 and 1.0 mm high over the face, with
  dimples of the same two depths as the inverse variant, so raised lands carry the
  load while the valleys between them act as micro-reservoirs and drains.
function: Under a water film it keeps the contact running - higher load capacity and
  visibly less wear - instead of letting a continuous film float the pad or trapped
  grit groove it; useful where a wipe stroke must glide rather than stick-slip.
mechanism: Converging gaps ahead of the bulges and cavitation inside the dimples generate
  extra hydrodynamic pressure, and the valleys sweep third-body particles off the
  sliding track. Most textured specimens had lower friction coefficients than untextured
  ones and every textured specimen wore better, with the 1 mm bulge best at 0.4 MPa
  over 50-350 rpm and again at 50 rpm and 0.8 MPa.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- flat FFF sliding faces of TPU + glass fibre, PLA, PETG and ABS screened for water-lubricated
  contact (0.4 mm nozzle, 0.2 mm layer, 2 perimeters, 100% rectilinear infill), Krupa
  2026 - compliant faces for wet sliding, not the rhombic pattern
- knurled soft faces printed in TPU 30D by FFF, Suder 2021 - a printed asperity texture
  measured dry, carried here only as filament-process evidence that ridged elastomer
  faces print and hold at grip loads
other_print_evidence:
- rhombic bulge and dimple textures 0.5 and 1.0 mm high printed in TPU, filament process
  not stated in the abstract, Cui 2020
- SLA (photopolymer resin) TPU/PMMA blends printed fully dense at 100% infill, TPU-rich
  surfaces fibrous and textured under FE-SEM, Zagabathuni 2026
actuation:
- passive
- host_jaw
parameters:
- name: texture_height_mm
  min: 0.5
  max: 1.0
  unit: mm
  note: both sign variants tested; 1 mm bulge best overall
- name: texture_layout
  min: null
  max: null
  unit: shape
  note: rhombic; dimple depth = bulge height in the source set. The library's biological
    analogue is the tree-frog hexagonal channel, so a hex variant belongs in the same
    sweep
- name: contact_pressure_MPa
  min: 0.4
  max: 0.8
  unit: MPa
  note: 0.4 MPa common working load, 0.8 MPa at the low-speed heavy-load case
- name: sliding_speed_rpm
  min: 50
  max: 350
  unit: rpm
  note: speed sweep of the counterface; 50 rpm is the worst case where the film nearly
    breaks
- name: static_contact_angle_deg
  min: 37.4
  max: 37.4
  unit: degrees
  note: SLA TPU:PMMA 7:3, the most hydrophilic and most swollen of that series (Zagabathuni
    2026); no FDM TPU contact angle reported in this seed
- name: water_swelling_pct
  min: 2.37
  max: 2.37
  unit: '%'
  note: after 18 h immersion, 7:3 blend - a wet-softening warning for any TPU-rich
    pad skin
- name: layer_height_mm
  min: 0.2
  max: 0.2
  unit: mm
  note: 0.2 mm layers make a 0.5-1.0 mm bulge a 3-5 layer feature, so the texture
    is printable directly instead of post-machined
references:
- doi: 10.1166/mex.2020.1761
  arxiv: null
  title: Influence of different rhombic surface textures on the tribological performance
    of water-lubricated bearings
  year: 2020
  resolved: true
- doi: 10.3390/ma19173593
  arxiv: null
  title: Tribological and Mechanical Performance of 3D-Printed Polymers for Water-Lubricated
    Sliding Bearings
  year: 2026
  resolved: true
- doi: 10.1002/pen.70879
  arxiv: null
  title: Composition-Dependent Mechanical, Thermal, and Surface Properties of Stereolithography-Printed
    TPU / PMMA Photopolymer Blends
  year: 2026
  resolved: true
- doi: 10.17973/mmsj.2021_12_2021127
  arxiv: null
  title: ANALYSIS OF INCREASING THE FRICTION FORCE OF THE ROBOT JAWS BY ADDING 3D
    PRINTED FLEXIBLE INSERTS
  year: 2021
  resolved: true
tags:
- wipe
- clean
- conform
- adhere
confidence: 0.55
status: parked
restricted: false
notes: 'Overlaps pad_tread (pattern hex_channel, blk_tree_frog_hexagon_channel_fdm_tread,
  blk_honeycomb_pad_face_true_contact_friction) and touches tip_nail_scoop for a squeegee
  line: the biological wet-channel idea is already bricked, and this card''s contribution
  is the engineering numbers for a printed texture (heights, sign, pressure, speed)
  plus the wetting data. Sign warning: this texture LOWERS the friction coefficient
  where a water film is present, the opposite of the dry knurl above, so it is a glide-and-drain
  face for wet wiping strokes and for shedding grit from a squeegee lip, not a grip
  face. The two are complementary, not competing: same printed TPU plate, knurl where
  dry grip is needed, rhombic valleys where the surface is wet. Doubt 1: the rhombic
  source says only ''3D-printed'' in its abstract, never FDM or filament, so by the
  brief''s rule it goes to other_print_evidence and the wet texture is unproven on
  a filament printer. Doubt 2: its specimen dimensions are not reported, so bio_scale_mm
  10-60 mm is an assumed contact patch, and print_scale_mm 20-60 mm was chosen as
  a fingertip pad that still spans a curved concave surface. Doubt 3: contact-angle
  and swelling figures come from SLA resin blends, not FDM, and are only a directional
  hint about wetting.'
provenance:
  query: printed TPU surface friction
  seed: rg031b
  source: s2
  worker: rg031b
  batch: 4
---

# Rhombic bulge texture for wet sliding contact

Organism: none - textured TPU face of a water-lubricated sliding contact, read as a wet wiping or squeegee face.

Structure. Arrays of printed rhombic bulges 0.5 and 1.0 mm high over the face, with dimples of the same two depths as the inverse variant, so raised lands carry the load while the valleys between them act as micro-reservoirs and drains.

Function. Under a water film it keeps the contact running - higher load capacity and visibly less wear - instead of letting a continuous film float the pad or trapped grit groove it; useful where a wipe stroke must glide rather than stick-slip.

Mechanism. Converging gaps ahead of the bulges and cavitation inside the dimples generate extra hydrodynamic pressure, and the valleys sweep third-body particles off the sliding track. Most textured specimens had lower friction coefficients than untextured ones and every textured specimen wore better, with the 1 mm bulge best at 0.4 MPa over 50-350 rpm and again at 50 rpm and 0.8 MPa.

Scale: organism 10 to 60 mm; proposed brick 20 to 60 mm.

FDM evidence:
- flat FFF sliding faces of TPU + glass fibre, PLA, PETG and ABS screened for water-lubricated contact (0.4 mm nozzle, 0.2 mm layer, 2 perimeters, 100% rectilinear infill), Krupa 2026 - compliant faces for wet sliding, not the rhombic pattern
- knurled soft faces printed in TPU 30D by FFF, Suder 2021 - a printed asperity texture measured dry, carried here only as filament-process evidence that ridged elastomer faces print and hold at grip loads

Other print evidence (not FDM):
- rhombic bulge and dimple textures 0.5 and 1.0 mm high printed in TPU, filament process not stated in the abstract, Cui 2020
- SLA (photopolymer resin) TPU/PMMA blends printed fully dense at 100% infill, TPU-rich surfaces fibrous and textured under FE-SEM, Zagabathuni 2026

References:
- Influence of different rhombic surface textures on the tribological performance of water-lubricated bearings (2020), doi:10.1166/mex.2020.1761
- Tribological and Mechanical Performance of 3D-Printed Polymers for Water-Lubricated Sliding Bearings (2026), doi:10.3390/ma19173593
- Composition-Dependent Mechanical, Thermal, and Surface Properties of Stereolithography-Printed TPU / PMMA Photopolymer Blends (2026), doi:10.1002/pen.70879
- ANALYSIS OF INCREASING THE FRICTION FORCE OF THE ROBOT JAWS BY ADDING 3D PRINTED FLEXIBLE INSERTS (2021), doi:10.17973/mmsj.2021_12_2021127

Notes. Overlaps pad_tread (pattern hex_channel, blk_tree_frog_hexagon_channel_fdm_tread, blk_honeycomb_pad_face_true_contact_friction) and touches tip_nail_scoop for a squeegee line: the biological wet-channel idea is already bricked, and this card's contribution is the engineering numbers for a printed texture (heights, sign, pressure, speed) plus the wetting data. Sign warning: this texture LOWERS the friction coefficient where a water film is present, the opposite of the dry knurl above, so it is a glide-and-drain face for wet wiping strokes and for shedding grit from a squeegee lip, not a grip face. The two are complementary, not competing: same printed TPU plate, knurl where dry grip is needed, rhombic valleys where the surface is wet. Doubt 1: the rhombic source says only '3D-printed' in its abstract, never FDM or filament, so by the brief's rule it goes to other_print_evidence and the wet texture is unproven on a filament printer. Doubt 2: its specimen dimensions are not reported, so bio_scale_mm 10-60 mm is an assumed contact patch, and print_scale_mm 20-60 mm was chosen as a fingertip pad that still spans a curved concave surface. Doubt 3: contact-angle and swelling figures come from SLA resin blends, not FDM, and are only a directional hint about wetting.
