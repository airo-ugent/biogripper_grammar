---
id: blk_salvinia_hair_array_wet_grip_skin
name: Salvinia hair-array wet-grip skin
organism: Salvinia molesta (giant salvinia) leaflet hair carpet; Nelumbo nucifera
  (lotus) papillae as the parallel case
structure: The dry upper face of a floating leaflet carries a carpet of free-tipped
  hairs whose arms fuse part-way up into egg-beater whorls, over cells wearing a finer
  waxy bloom; the lotus case is the same two-scale idea built as papillae under a
  nanocrystalline wax layer.
function: The texture pins air against the surface so the leaf never wets, keeping
  it dry, buoyant, gas-exchanging and self-cleaning while the water line sits low
  between the hairs.
mechanism: 'Nothing flat reaches the object: liquid is squeezed out of the contact
  and held as a plastron in the valleys, so the pad bears on the counterface through
  the tips of a coarse resilient texture with the film broken. A gripper skin built
  on that principle keeps a high friction coefficient on glass, steel and cardboard
  while wet or oily, and it sheds contamination instead of smearing it around.'
bio_scale_mm:
- 1.0
- 25.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence:
- FFF surface-textured thermoplastic microfibre composites printed as textured traction
  faces; the FFF versions beat injection moulding on every composition, with ice traction
  0.58 for hBN and 0.121 oil traction for the patented texture, Islam 2024
other_print_evidence:
- template-replica flexible superhydrophobic skin fitted to a soft gripper (template
  method, filament process not stated), Wang 2022
- SLA-printed giant-salvinia-leaf texture tested alongside snake and shark textures
  in pin-on-disc, Khafidh 2026
- 3D-printed superhydrophobic surfaces reviewed for the trade-off between mechanical
  strength, durability and scaling (Amjad et al., summarised in Hossain 2026)
actuation:
- passive
- host_jaw
parameters:
- name: hair pitch
  min: 0.5
  max: 3.0
  unit: mm
  note: inferred from an FDM-printable mushroom/hair array; no source states a hair
    spacing
- name: hair height
  min: 1.0
  max: 6.0
  unit: mm
  note: tall enough to hold a plastron under load; cantilever buckling sets the top
    end
- name: hair tip diameter
  min: 0.4
  max: 1.2
  unit: mm
  note: 0.4 mm extrusion width (Tawk 2022) is the practical floor for a free-standing
    TPU tip
- name: contact area fraction
  min: 5
  max: 30
  unit: '%'
  note: 'inferred: low solid fraction is what keeps the air layer, high fraction is
    what carries grip'
- name: valley depth for liquid drainage
  min: 0.3
  max: 2.0
  unit: mm
  note: Kaleem 2024 shows deep pockets pull lubricant out of contact; same geometry
    does double duty here
- name: backing pad thickness
  min: 3.0
  max: 8.0
  unit: mm
  note: soft backing keeps the tips in contact on a curved surface; no source number
- name: secondary (wax-scale) texture
  min: null
  max: null
  unit: mm
  note: sub-micrometre bloom, not reproducible by FDM; accept contact-angle loss
references:
- doi: 10.1007/s00339-022-05599-6
  arxiv: null
  title: A soft gripper with contamination resistance and large friction coefficient
  year: 2022
  resolved: true
- doi: 10.1002/pen.27022
  arxiv: null
  title: Enhancing friction with additively manufactured surface‐textured polymer
    composites
  year: 2024
  resolved: true
- doi: 10.32497/jrm.v21i2.7660
  arxiv: null
  title: Tribological Performance of Bio-Inspired Surface Textures Fabricated by SLA
    3D Printing
  year: 2026
  resolved: true
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
tags:
- adhere
- wipe
- grasp
- clean
- conform
confidence: 0.45
status: parked
restricted: false
notes: 'Overlaps blk_air_entrapping_underwater_mushroom_array (plastron mechanics),
  blk_lotus_leaf_micro_hair_self_cleaning (the lotus half) and ''Elongated pad cells
  for wet friction'' plus ''Foamed TPU stable-friction wiping skin'' on the pad side.
  What this card adds is gripper-level evidence for wet wiping, which the library''s
  mushroom cards carry only as surface science: the superhydrophobic-skin gripper
  shows a higher friction coefficient than the standard skin on glass, cardboard and
  steel, and at usual gripping force on a 250 ml beaker it holds at least 100% better
  when contaminated and 170% better under liquid lubrication (Wang 2022). Doubts:
  (1) the FDM entry is traction-polymer evidence, not a printed Salvinia skin, so
  treat the FDM requirement as indirect; (2) grip contact pressures of order 1 MPa
  (Kaleem 2024) are far above what a mm-scale hair array can hold air against, so
  expect partial wetting and design the valleys for drainage rather than plastron;
  (3) Wang 2022 never names an organism, and Salvinia comes from Khafidh''s texture
  list while lotus comes from the review, so the taxonomy pairing is mine; (4) print_scale_mm
  chosen as a fingertip pad because no printed version exists.'
provenance:
  query: 3D printed textured surface friction gripper
  seed: g025
  source: openalex
  worker: g025
  batch: 3
---

# Salvinia hair-array wet-grip skin

Organism: Salvinia molesta (giant salvinia) leaflet hair carpet; Nelumbo nucifera (lotus) papillae as the parallel case.

Structure. The dry upper face of a floating leaflet carries a carpet of free-tipped hairs whose arms fuse part-way up into egg-beater whorls, over cells wearing a finer waxy bloom; the lotus case is the same two-scale idea built as papillae under a nanocrystalline wax layer.

Function. The texture pins air against the surface so the leaf never wets, keeping it dry, buoyant, gas-exchanging and self-cleaning while the water line sits low between the hairs.

Mechanism. Nothing flat reaches the object: liquid is squeezed out of the contact and held as a plastron in the valleys, so the pad bears on the counterface through the tips of a coarse resilient texture with the film broken. A gripper skin built on that principle keeps a high friction coefficient on glass, steel and cardboard while wet or oily, and it sheds contamination instead of smearing it around.

Scale: organism 1 to 25 mm; proposed brick 45 to 90 mm.

FDM evidence:
- FFF surface-textured thermoplastic microfibre composites printed as textured traction faces; the FFF versions beat injection moulding on every composition, with ice traction 0.58 for hBN and 0.121 oil traction for the patented texture, Islam 2024

Other print evidence (not FDM):
- template-replica flexible superhydrophobic skin fitted to a soft gripper (template method, filament process not stated), Wang 2022
- SLA-printed giant-salvinia-leaf texture tested alongside snake and shark textures in pin-on-disc, Khafidh 2026
- 3D-printed superhydrophobic surfaces reviewed for the trade-off between mechanical strength, durability and scaling (Amjad et al., summarised in Hossain 2026)

References:
- A soft gripper with contamination resistance and large friction coefficient (2022), doi:10.1007/s00339-022-05599-6
- Enhancing friction with additively manufactured surface‐textured polymer composites (2024), doi:10.1002/pen.27022
- Tribological Performance of Bio-Inspired Surface Textures Fabricated by SLA 3D Printing (2026), doi:10.32497/jrm.v21i2.7660
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03

Notes. Overlaps blk_air_entrapping_underwater_mushroom_array (plastron mechanics), blk_lotus_leaf_micro_hair_self_cleaning (the lotus half) and 'Elongated pad cells for wet friction' plus 'Foamed TPU stable-friction wiping skin' on the pad side. What this card adds is gripper-level evidence for wet wiping, which the library's mushroom cards carry only as surface science: the superhydrophobic-skin gripper shows a higher friction coefficient than the standard skin on glass, cardboard and steel, and at usual gripping force on a 250 ml beaker it holds at least 100% better when contaminated and 170% better under liquid lubrication (Wang 2022). Doubts: (1) the FDM entry is traction-polymer evidence, not a printed Salvinia skin, so treat the FDM requirement as indirect; (2) grip contact pressures of order 1 MPa (Kaleem 2024) are far above what a mm-scale hair array can hold air against, so expect partial wetting and design the valleys for drainage rather than plastron; (3) Wang 2022 never names an organism, and Salvinia comes from Khafidh's texture list while lotus comes from the review, so the taxonomy pairing is mine; (4) print_scale_mm chosen as a fingertip pad because no printed version exists.
