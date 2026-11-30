---
id: blk_tpu_toughened_pla_blend_printing
name: TPU-toughened PLA blend printing
organism: None reported (feedstock study on TPU-modified PLA and ABS filaments for
  fused filament fabrication; no organism in the source).
structure: A material-extrusion part whose matrix is PLA carrying a dispersed thermoplastic
  polyurethane phase at 10-50 wt%, compounded on a single screw and drawn into filament
  before printing; the same blend range is run in ABS for comparison, and test geometry
  is standard tensile bars.
function: Supplies the ductility and energy absorption that neat PLA and ABS lack,
  which is exactly what limits a printed finger bracket, a scraper root or a thin
  flexure wall from surviving repeated deflection. Roughly doubles PLA toughness without
  abandoning PLA as the print material.
mechanism: 'The dispersed elastomer phase interrupts localised craze and void growth:
  digital image correlation shows the deformation field changing from brittle localisation
  in the neat polymer to distributed plastic strain across the blend, reaching nearly
  a twofold toughness gain in PLA at 20 wt% TPU and +221.4% in ABS at 30 wt%. TPU
  simultaneously disrupts the PLA crystallites, so the DSC melting peak drops from
  167 degC (commercial PLA) to about 151 degC and, at high TPU content, the glass
  transition disappears altogether as chain mobility falls, meaning blend ratio moves
  the print window and the stiffness together.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence:
- ASTM D638 Type I tensile specimens, PLA/TPU and ABS/TPU blend filaments (10-50 wt%
  TPU), printed by material extrusion, five per composition, Demirtas 2026
other_print_evidence: []
actuation:
- passive
parameters:
- name: TPU fraction in PLA matrix
  min: 10
  max: 50
  unit: wt%
  note: largest PLA gain reported near 20 wt%; above that Tg becomes undetectable
- name: TPU fraction in ABS matrix
  min: 10
  max: 50
  unit: wt%
  note: peak +221.4% toughness at 30 wt%; ABS named only as the comparison matrix,
    outside our TPU/PETG/PLA palette
- name: melt temperature window
  min: 151
  max: 167
  unit: degC
  note: DSC melting peak of commercial PLA filament versus the TPU-loaded filaments;
    use to set nozzle temperature for a blend
- name: toughness gain over neat PLA
  min: 0
  max: 100
  unit: '%'
  note: nearly twofold at 20 wt% TPU
- name: flexural wall thickness
  min: null
  max: null
  unit: mm
  note: not reported; only standard tensile geometry was printed
references:
- doi: 10.3390/polym18080949
  arxiv: null
  title: Composition-Dependent Mechanical and Thermal Behavior of TPU-Modified PLA
    and ABS Filaments for FDM Applications
  year: 2026
  resolved: true
- doi: 10.7240/jeps.1674753
  arxiv: null
  title: 'Production of TPU-reinforced 3D printing PLA filaments: Structural, Phase
    Transition and Crystallinity Properties'
  year: 2025
  resolved: true
tags:
- stiffen
- conform
- scrape
- brush
confidence: 0.65
status: verified
restricted: false
notes: 'Overlap: this is a one-material route to the stiffness gradient that blk_graded_multi_material_compliant_finger
  and blk_infill_graded_tpu_friction_face get from multi-material printing or infill
  grading, and it strengthens the thin-wall-PLA case already carried by blk_thin_wall_pla_bristle_beats_soft_resin.
  The Soykan record is cited for the filament-side thermal evidence (five-channel
  extrusion of TPU-reinforced PLA, ATR-FTIR and DSC) but is NOT in fdm_evidence because
  its abstract never says a part was printed, only filaments made; Demirtas is the
  only entry there. print_scale_mm is my own proposal for the size of a PLA finger
  bracket or scraper blade that would need toughening, not a source number; bio_scale_mm
  [0,0] = no organism, no size. Doubt: blend ratio control is a feedstock problem,
  so a brick template can specify a commercial PLA/TPU blend but cannot tune 20 wt%
  at the printer.'
provenance:
  query: TPU brush filaments
  seed: rt008
  source: crossref
  worker: rt008
  batch: 3
---

# TPU-toughened PLA blend printing

Organism: None reported (feedstock study on TPU-modified PLA and ABS filaments for fused filament fabrication; no organism in the source)..

Structure. A material-extrusion part whose matrix is PLA carrying a dispersed thermoplastic polyurethane phase at 10-50 wt%, compounded on a single screw and drawn into filament before printing; the same blend range is run in ABS for comparison, and test geometry is standard tensile bars.

Function. Supplies the ductility and energy absorption that neat PLA and ABS lack, which is exactly what limits a printed finger bracket, a scraper root or a thin flexure wall from surviving repeated deflection. Roughly doubles PLA toughness without abandoning PLA as the print material.

Mechanism. The dispersed elastomer phase interrupts localised craze and void growth: digital image correlation shows the deformation field changing from brittle localisation in the neat polymer to distributed plastic strain across the blend, reaching nearly a twofold toughness gain in PLA at 20 wt% TPU and +221.4% in ABS at 30 wt%. TPU simultaneously disrupts the PLA crystallites, so the DSC melting peak drops from 167 degC (commercial PLA) to about 151 degC and, at high TPU content, the glass transition disappears altogether as chain mobility falls, meaning blend ratio moves the print window and the stiffness together.

Scale: organism 0 to 0 mm; proposed brick 40 to 120 mm.

FDM evidence:
- ASTM D638 Type I tensile specimens, PLA/TPU and ABS/TPU blend filaments (10-50 wt% TPU), printed by material extrusion, five per composition, Demirtas 2026

References:
- Composition-Dependent Mechanical and Thermal Behavior of TPU-Modified PLA and ABS Filaments for FDM Applications (2026), doi:10.3390/polym18080949
- Production of TPU-reinforced 3D printing PLA filaments: Structural, Phase Transition and Crystallinity Properties (2025), doi:10.7240/jeps.1674753

Notes. Overlap: this is a one-material route to the stiffness gradient that blk_graded_multi_material_compliant_finger and blk_infill_graded_tpu_friction_face get from multi-material printing or infill grading, and it strengthens the thin-wall-PLA case already carried by blk_thin_wall_pla_bristle_beats_soft_resin. The Soykan record is cited for the filament-side thermal evidence (five-channel extrusion of TPU-reinforced PLA, ATR-FTIR and DSC) but is NOT in fdm_evidence because its abstract never says a part was printed, only filaments made; Demirtas is the only entry there. print_scale_mm is my own proposal for the size of a PLA finger bracket or scraper blade that would need toughening, not a source number; bio_scale_mm [0,0] = no organism, no size. Doubt: blend ratio control is a feedstock problem, so a brick template can specify a commercial PLA/TPU blend but cannot tune 20 wt% at the printer.
