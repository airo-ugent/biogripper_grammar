---
id: blk_shark_riblet_directional_friction_facing
name: Shark riblet directional friction facing
organism: Selachimorpha (sharks), dermal denticles (placoid scales) of the flank skin
structure: Armoured skin of tile-like denticles, each a crown carrying rearward ridges
  and a spine, so the coat is a dense field of aligned micro-grooves rather than a
  smooth sheet. The same aligned-groove idea is what the printed 'shark micro-riblet'
  texture copies.
function: In water the riblets damp cross-flow and cut swimming drag; on the flank
  they also resist abrasion and make the skin slick one way and grabby the other,
  like the asymmetric micro-barbs the review credits to fish scales.
mechanism: Hard ridge crests carry the load, so a pad dragged across the grooves ploughs
  and interlocks instead of gliding, which makes the tangential force direction-dependent.
  The printed riblet texture gave the highest friction force of five bio-textures
  in pin-on-disc, above even the snake ventral scale, and the same groove field drains
  liquid and debris out of the contact.
bio_scale_mm:
- 0.1
- 2.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence:
- FFF surface-textured thermoplastic microfibre composites (hBN, GNP, SEBS or silica
  filled) printed as traction faces, Islam 2024
- FDM PC-ABS friction specimens whose coefficient of friction is set by layer thickness,
  build orientation and raster angle, with the best grip at a 0.127 mm layer and a
  90 degree build orientation (cited as Mohamed's result in the introduction of Kaleem
  2024)
other_print_evidence:
- SLA-printed shark micro-riblet, snake dorsal/ventral and giant salvinia textures,
  pin-on-disc at 10 N and 200 RPM, Khafidh 2026
- 'SLM as-built maraging tool-steel clamp faces against CNC-finished ones: static
  COF 0.350 vs 0.128 and kinetic 0.280 vs 0.110 at 1.00 MPa in boundary lubrication,
  Kaleem 2024 (metal powder bed, not filament)'
actuation:
- passive
- host_jaw
parameters:
- name: riblet pitch
  min: 0.4
  max: 3.0
  unit: mm
  note: neither print source states a riblet size; 0.4 mm is the FDM road width used
    in Tawk 2022, so it is the practical floor
- name: ridge height
  min: 0.09
  max: 0.3
  unit: mm
  note: one to a few layer heights; 0.1 mm layer height is the TPU gripper setting
    in Tawk 2022
- name: groove aspect ratio (height/pitch)
  min: 0.1
  max: 1.0
  unit: '-'
  note: inferred range, not reported
- name: ridge flank rake
  min: 20
  max: 90
  unit: deg
  note: rearward-raked barbs per the review; no number given
- name: raster angle to sliding direction
  min: 0
  max: 90
  unit: deg
  note: Kaleem 2024 measured different Ra/Rz longitudinal vs transverse (staircasing)
    and cites raster-angle control of FDM COF, so print direction is a friction dial
- name: normal load
  min: 10
  max: 10
  unit: N
  note: Khafidh 2026 pin-on-disc condition
- name: contact pressure
  min: 0.1
  max: 1.0
  unit: MPa
  note: Kaleem 2024 test pressure; riblet benefit may vanish as asperity contact hardens
- name: facing area
  min: 2000
  max: 8000
  unit: mm2
  note: fingertip or palm patch sized to the 45-90 mm print scale
references:
- doi: 10.32497/jrm.v21i2.7660
  arxiv: null
  title: Tribological Performance of Bio-Inspired Surface Textures Fabricated by SLA
    3D Printing
  year: 2026
  resolved: true
- doi: 10.21203/rs.3.rs-3979135/v1
  arxiv: null
  title: Friction coefficients of 3D printed tool surfaces
  year: 2024
  resolved: true
- doi: 10.1002/pen.27022
  arxiv: null
  title: Enhancing friction with additively manufactured surface‐textured polymer
    composites
  year: 2024
  resolved: true
- doi: 10.24874/ti.2109.01.26.03
  arxiv: null
  title: 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional
    Surface Design
  year: 2026
  resolved: true
- doi: 10.3389/frobt.2021.799230
  arxiv: null
  title: A 3D Printed Modular Soft Gripper Integrated With Metamaterials for Conformal
    Grasping
  year: 2022
  resolved: true
tags:
- grasp
- wipe
- scrape
- adhere
- conform
confidence: 0.62
status: merged
restricted: false
notes: 'Overlaps blk_spinule_friction_on_shark_skin (same organism, drag-side framing)
  and ''Print layer-ridge friction and sealing control'' (the raster-ridge lever).
  What this card adds: a measured friction RANKING of printed bio-textures (riblet
  highest at 3.58 N, snake ventral lowest at 2.82 N, snake dorsal lowest wear 0.0025
  g, all SLA, Khafidh 2026) and the as-built-versus-finished COF jump (0.350 vs 0.128,
  Kaleem 2024), i.e. that print roughness and print direction are themselves the grip,
  plus the FFF traction-composite route (ice 0.58, oil 0.121) showing filament textures
  hold traction on lubricated counterfaces. Doubt: no source in this seed FDM-printed
  a shark-riblet gripper skin or tested one in a grip; the polymer numbers come from
  tribology specimens, so the ranking is evidence about textures, not about fingers.
  The riblet-vs-friction direction flips between flow (drag down) and dry/solid contact
  (friction up), which is worth a bench check. bio_scale_mm is my inference (denticle
  crown to ridge spacing); no source reports denticle dimensions, so treat it as unsourced
  sizing guidance only.'
provenance:
  query: 3D printed textured surface friction gripper
  seed: g025
  source: openalex
  worker: g025
  batch: 3
---

# Shark riblet directional friction facing

Organism: Selachimorpha (sharks), dermal denticles (placoid scales) of the flank skin.

Structure. Armoured skin of tile-like denticles, each a crown carrying rearward ridges and a spine, so the coat is a dense field of aligned micro-grooves rather than a smooth sheet. The same aligned-groove idea is what the printed 'shark micro-riblet' texture copies.

Function. In water the riblets damp cross-flow and cut swimming drag; on the flank they also resist abrasion and make the skin slick one way and grabby the other, like the asymmetric micro-barbs the review credits to fish scales.

Mechanism. Hard ridge crests carry the load, so a pad dragged across the grooves ploughs and interlocks instead of gliding, which makes the tangential force direction-dependent. The printed riblet texture gave the highest friction force of five bio-textures in pin-on-disc, above even the snake ventral scale, and the same groove field drains liquid and debris out of the contact.

Scale: organism 0.1 to 2 mm; proposed brick 45 to 90 mm.

FDM evidence:
- FFF surface-textured thermoplastic microfibre composites (hBN, GNP, SEBS or silica filled) printed as traction faces, Islam 2024
- FDM PC-ABS friction specimens whose coefficient of friction is set by layer thickness, build orientation and raster angle, with the best grip at a 0.127 mm layer and a 90 degree build orientation (cited as Mohamed's result in the introduction of Kaleem 2024)

Other print evidence (not FDM):
- SLA-printed shark micro-riblet, snake dorsal/ventral and giant salvinia textures, pin-on-disc at 10 N and 200 RPM, Khafidh 2026
- SLM as-built maraging tool-steel clamp faces against CNC-finished ones: static COF 0.350 vs 0.128 and kinetic 0.280 vs 0.110 at 1.00 MPa in boundary lubrication, Kaleem 2024 (metal powder bed, not filament)

References:
- Tribological Performance of Bio-Inspired Surface Textures Fabricated by SLA 3D Printing (2026), doi:10.32497/jrm.v21i2.7660
- Friction coefficients of 3D printed tool surfaces (2024), doi:10.21203/rs.3.rs-3979135/v1
- Enhancing friction with additively manufactured surface‐textured polymer composites (2024), doi:10.1002/pen.27022
- 3D Printed Biomimetic Interfaces with Anisotropic Friction and Functional Surface Design (2026), doi:10.24874/ti.2109.01.26.03
- A 3D Printed Modular Soft Gripper Integrated With Metamaterials for Conformal Grasping (2022), doi:10.3389/frobt.2021.799230

Notes. Overlaps blk_spinule_friction_on_shark_skin (same organism, drag-side framing) and 'Print layer-ridge friction and sealing control' (the raster-ridge lever). What this card adds: a measured friction RANKING of printed bio-textures (riblet highest at 3.58 N, snake ventral lowest at 2.82 N, snake dorsal lowest wear 0.0025 g, all SLA, Khafidh 2026) and the as-built-versus-finished COF jump (0.350 vs 0.128, Kaleem 2024), i.e. that print roughness and print direction are themselves the grip, plus the FFF traction-composite route (ice 0.58, oil 0.121) showing filament textures hold traction on lubricated counterfaces. Doubt: no source in this seed FDM-printed a shark-riblet gripper skin or tested one in a grip; the polymer numbers come from tribology specimens, so the ranking is evidence about textures, not about fingers. The riblet-vs-friction direction flips between flow (drag down) and dry/solid contact (friction up), which is worth a bench check. bio_scale_mm is my inference (denticle crown to ridge spacing); no source reports denticle dimensions, so treat it as unsourced sizing guidance only.
