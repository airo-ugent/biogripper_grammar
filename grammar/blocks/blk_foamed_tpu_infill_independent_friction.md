---
id: blk_foamed_tpu_infill_independent_friction
name: Foamed TPU infill-independent friction face
organism: None named (fused-filament TPU tribology specimens; Brăileanu et al. 2025
  reports no organism)
structure: 'A flat rubbing skin printed in one of two filament families: a foaming
  TPU whose extrudate expands into a cellular interior as it is laid down, versus
  a dense 98A TPU, both built as 40 mm x 10 mm discs over a gyroid lattice whose density
  is set from 10 % to 100 %, with two perimeter walls and four solid Archimedean surface
  layers at 0.2 mm layer height.'
function: Gives a gripper a rubbing face whose grip can be chosen twice over - by
  filament and by infill - so the same pad shape can be made to bite hard or to slide,
  and can be graded within one print without changing the outer surface.
mechanism: 'With the dense TPU the face is backed by whatever lattice sits under it:
  at 10 % gyroid the skin deflects and ploughs under the counterpart and the coefficient
  is 1.174, while at 100 % the solid backing holds the skin down and the coefficient
  falls to 0.371, a factor of three. The foamed TPU instead yields as a bulk cellular
  solid, so its coefficient stays in the 0.585-0.729 band at every infill and its
  roughness barely changes, which is why the paper nominates it where a stable surface
  finish and low adhesive wear matter and the dense TPU where energy absorption matters.
  Load sharing between skin and cellular substructure, not surface chemistry, is what
  moves the number.'
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence:
- 'Foamed TPU rubbing discs 40 mm x 10 mm, FILAFLEX FOAMY 70A (Recreus) on a Creality
  K1C at 230 C, 20 mm/s, 0.2 mm layers, gyroid infill 10-100 %, ball-on-disc ASTM
  G99-17 at 5 N and 150 mm/s: Brăileanu 2025'
- 'Dense TPU rubbing discs, same geometry and printer, SMARTFIL FLEX 98A (Innovafil)
  at 230 C, 30 mm/s, gyroid infill 10-100 %: Brăileanu 2025'
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: gyroid infill density
  min: 10
  max: 100
  unit: '%'
  note: Brăileanu 2025 tested 10, 30, 50, 70, 90, 100 %; the whole friction swing
    of the dense TPU lives inside this knob
- name: coefficient of friction, dense 98A TPU
  min: 0.371
  max: 1.174
  unit: '-'
  note: 'Brăileanu 2025: 100 % infill to 10 % infill; ball-on-disc, 5 N, 150 mm/s'
- name: coefficient of friction, foamed 70A TPU
  min: 0.585
  max: 0.729
  unit: '-'
  note: 'Brăileanu 2025: flat across all six infill densities - the infill-independent
    case'
- name: filament hardness
  min: 70
  max: 98
  unit: Shore A
  note: foamed FILAFLEX FOAMY 70A vs SMARTFIL FLEX 98A
- name: layer height
  min: 0.2
  max: 0.2
  unit: mm
  note: Brăileanu 2025; two perimeter walls and four solid Archimedean top/bottom
    layers over the gyroid
- name: surface texture pattern
  min: null
  max: null
  unit: '-'
  note: Archimedean (concentric) external pattern for the solid layers; the paper
    compares roughness between the two filaments but the numeric profile values sit
    past the 20k-character text extract
- name: elongation at break
  min: 244.5
  max: 740
  unit: '%'
  note: 'Brăileanu 2025 manufacturer data: dense TPU XY plane 244.5 % vs foamed 740
    %; tensile strength 16.8 MPa vs 37 MPa'
- name: recycled PU foam loading in TPU
  min: 15
  max: 50
  unit: wt%
  note: 'Lancaster 2026 (abstract only): damping rises ~19 % while absorbed energy
    falls ~52-59 %; static ice friction falls ~18 % and abrasion resistance ~44 %
    as foam loading rises - process not stated as printing'
references:
- doi: 10.3390/polym17192716
  arxiv: null
  title: 'Structure-Property-Performance Relationships in Thermoplastic Polyurethane:
    Influence of Infill Density and Surface Texture'
  year: 2025
  resolved: true
- doi: 10.1002/mame.70297
  arxiv: null
  title: Valorization of Mattress Waste into Thermoplastic Polyurethane (TPU)-Based
    Composites for Footwear Midsoles and Outsoles
  year: 2026
  resolved: true
tags:
- wipe
- adhere
- conform
- clean
confidence: 0.8
status: merged
restricted: false
notes: 'Deliberate overlap: this is the mechanism of two existing bricks from the
  same paper - blk_foamed_tpu_stable_friction_wiping_skin (status parked) and blk_infill_graded_tpu_friction_face
  (status merged). It is offered rather than withheld because it adds (a) the paired
  numeric coefficients of friction against infill density, which is the calibration
  a template needs, and (b) a second reference, 10.1002/mame.70297, which no existing
  card cites. Recommendation to the curator: fold these numbers into the parked brick
  instead of promoting a third foam-TPU friction brick. Lancaster 2026 stays out of
  fdm_evidence because its abstract never says filament or fused deposition - it is
  a melt-blended/compression TPU-recycled-PU footwear compound - so it contributes
  only the last parameter row and a directional warning that adding waste foam to
  TPU costs grip as well as abrasion resistance. bio_scale_mm [10, 40] is the specimen
  (disc 40 mm diameter, 10 mm high), not an organism; there is no organism. print_scale_mm
  [30, 60] maps that 40 mm disc onto a fingertip or palm wiping skin on a cobot pad.
  Residual gaps: g014/03.txt is truncated at about 20,000 characters, so results and
  discussion were unavailable and all quantitative claims above come from the abstract
  and methods; the paper''s own account of in-print foaming (nozzle temperature sweeping
  Shore 55A to 92A, 1.4-1.6x volumetric expansion, colourFabb VarioShore, attributed
  to Iacob et al. inside its introduction) is second-hand and I did not read that
  paper, so it is neither in references nor parameters - it is a lead worth a separate
  seed.'
provenance:
  query: foamed TPU friction coefficient fabric
  seed: g014
  source: s2
  worker: g014
  batch: 3
---

# Foamed TPU infill-independent friction face

Organism: None named (fused-filament TPU tribology specimens; Brăileanu et al. 2025 reports no organism).

Structure. A flat rubbing skin printed in one of two filament families: a foaming TPU whose extrudate expands into a cellular interior as it is laid down, versus a dense 98A TPU, both built as 40 mm x 10 mm discs over a gyroid lattice whose density is set from 10 % to 100 %, with two perimeter walls and four solid Archimedean surface layers at 0.2 mm layer height.

Function. Gives a gripper a rubbing face whose grip can be chosen twice over - by filament and by infill - so the same pad shape can be made to bite hard or to slide, and can be graded within one print without changing the outer surface.

Mechanism. With the dense TPU the face is backed by whatever lattice sits under it: at 10 % gyroid the skin deflects and ploughs under the counterpart and the coefficient is 1.174, while at 100 % the solid backing holds the skin down and the coefficient falls to 0.371, a factor of three. The foamed TPU instead yields as a bulk cellular solid, so its coefficient stays in the 0.585-0.729 band at every infill and its roughness barely changes, which is why the paper nominates it where a stable surface finish and low adhesive wear matter and the dense TPU where energy absorption matters. Load sharing between skin and cellular substructure, not surface chemistry, is what moves the number.

Scale: organism 10 to 40 mm; proposed brick 30 to 60 mm.

FDM evidence:
- Foamed TPU rubbing discs 40 mm x 10 mm, FILAFLEX FOAMY 70A (Recreus) on a Creality K1C at 230 C, 20 mm/s, 0.2 mm layers, gyroid infill 10-100 %, ball-on-disc ASTM G99-17 at 5 N and 150 mm/s: Brăileanu 2025
- Dense TPU rubbing discs, same geometry and printer, SMARTFIL FLEX 98A (Innovafil) at 230 C, 30 mm/s, gyroid infill 10-100 %: Brăileanu 2025

References:
- Structure-Property-Performance Relationships in Thermoplastic Polyurethane: Influence of Infill Density and Surface Texture (2025), doi:10.3390/polym17192716
- Valorization of Mattress Waste into Thermoplastic Polyurethane (TPU)-Based Composites for Footwear Midsoles and Outsoles (2026), doi:10.1002/mame.70297

Notes. Deliberate overlap: this is the mechanism of two existing bricks from the same paper - blk_foamed_tpu_stable_friction_wiping_skin (status parked) and blk_infill_graded_tpu_friction_face (status merged). It is offered rather than withheld because it adds (a) the paired numeric coefficients of friction against infill density, which is the calibration a template needs, and (b) a second reference, 10.1002/mame.70297, which no existing card cites. Recommendation to the curator: fold these numbers into the parked brick instead of promoting a third foam-TPU friction brick. Lancaster 2026 stays out of fdm_evidence because its abstract never says filament or fused deposition - it is a melt-blended/compression TPU-recycled-PU footwear compound - so it contributes only the last parameter row and a directional warning that adding waste foam to TPU costs grip as well as abrasion resistance. bio_scale_mm [10, 40] is the specimen (disc 40 mm diameter, 10 mm high), not an organism; there is no organism. print_scale_mm [30, 60] maps that 40 mm disc onto a fingertip or palm wiping skin on a cobot pad. Residual gaps: g014/03.txt is truncated at about 20,000 characters, so results and discussion were unavailable and all quantitative claims above come from the abstract and methods; the paper's own account of in-print foaming (nozzle temperature sweeping Shore 55A to 92A, 1.4-1.6x volumetric expansion, colourFabb VarioShore, attributed to Iacob et al. inside its introduction) is second-hand and I did not read that paper, so it is neither in references nor parameters - it is a lead worth a separate seed.
