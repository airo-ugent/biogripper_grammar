---
id: blk_mixed_stiffness_scratch_and_gather_tooth
name: Mixed-stiffness scratch-and-gather tooth row
organism: Paludomid species flock, Lake Tanganyika (freshwater Gastropoda)
structure: One radular ribbon carrying different tooth types side by side, each with
  its own cusp mechanics, set into a common chitinous membrane. Krings and colleagues
  relate these types to soft, solid or mixed feeding substrates across a whole species
  flock.
function: A single rasp pass both abrades material off a hard surface and collects
  it, because the stiff-toothed types cut while the compliant types sweep, at the
  same instant and on the same tool.
mechanism: 'Cusp stiffness decides a tooth''s role: stiffer cusps concentrate load
  and scratch, compliant ones deflect and gather. Analysing tooth shape alone does
  not consistently reflect the ecological specialisation, while the measured hardness
  and elasticity do, so the row behaves as a stiffness-programmed tool rather than
  a shape-programmed one. Rows are load-shared, so a soft gather element can sit next
  to a stiff scratch element without either being over-stressed.'
bio_scale_mm:
- 0.5
- 6.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: rasp band length
  min: 20
  max: 60
  unit: mm
  note: fingertip-scale band
- name: tooth element pitch
  min: 1.5
  max: 5
  unit: mm
  note: print value; sources give no dimensions
- name: rows per band
  min: 3
  max: 12
  unit: count
  note: multiple transverse rows as in a radula ribbon
- name: hard/soft element hardness contrast
  min: 20
  max: 50
  unit: Shore A points
  note: the scratch-vs-gather split, printed as two filaments or two infill schedules
- name: backing membrane thickness
  min: 0.8
  max: 2.5
  unit: mm
  note: flexible substrate carrying both element types
- name: row stagger offset
  min: 0
  max: 2.5
  unit: mm
  note: keeps continuous contact along the stroke
references:
- doi: 10.1186/s12862-021-01754-4
  arxiv: null
  title: Trophic specialisation reflected by radular tooth material properties in
    an “ancient” Lake Tanganyikan gastropod species flock
  year: 2021
  resolved: true
- doi: 10.2139/ssrn.3813472
  arxiv: null
  title: Gradients of Mechanical Properties in Taenioglossan Radular Teeth is Linked
    with Specific Function and Ecological Niche
  year: 2021
  resolved: true
tags:
- scrape
- brush
- wipe
- clean
confidence: 0.65
status: parked
restricted: false
notes: 'OVERLAP: blk_mollusc_radular_tooth_ribbon, blk_gastropod_rasping_ribbon_on_chitin,
  blk_collectively_loaded_radular_tooth_rows and blk_advancing_radular_tooth_row_ribbon
  already give the ribbon-plus-rows structure. The addition is the design rule from
  measured properties: pair a stiff scratch element and a compliant gather element
  in one band so loosening and pickup happen in a single pass, and specify tip families
  by stiffness rather than silhouette, since morphology alone tracked diet inconsistently.
  Direct fit for the cleaning brief (scrape then collect in one stroke). ''tendon''
  is listed only because the existing radula ribbon cards use it for row advance -
  these sources say nothing about drive. No source printed this; print_scale_mm is
  the band footprint on a fingertip, not a tooth.'
provenance:
  query: radular tooth mechanical properties
  seed: z010
  source: crossref
  worker: z010
  batch: 2
---

# Mixed-stiffness scratch-and-gather tooth row

Organism: Paludomid species flock, Lake Tanganyika (freshwater Gastropoda).

Structure. One radular ribbon carrying different tooth types side by side, each with its own cusp mechanics, set into a common chitinous membrane. Krings and colleagues relate these types to soft, solid or mixed feeding substrates across a whole species flock.

Function. A single rasp pass both abrades material off a hard surface and collects it, because the stiff-toothed types cut while the compliant types sweep, at the same instant and on the same tool.

Mechanism. Cusp stiffness decides a tooth's role: stiffer cusps concentrate load and scratch, compliant ones deflect and gather. Analysing tooth shape alone does not consistently reflect the ecological specialisation, while the measured hardness and elasticity do, so the row behaves as a stiffness-programmed tool rather than a shape-programmed one. Rows are load-shared, so a soft gather element can sit next to a stiff scratch element without either being over-stressed.

Scale: organism 0.5 to 6 mm; proposed brick 20 to 60 mm.

References:
- Trophic specialisation reflected by radular tooth material properties in an “ancient” Lake Tanganyikan gastropod species flock (2021), doi:10.1186/s12862-021-01754-4
- Gradients of Mechanical Properties in Taenioglossan Radular Teeth is Linked with Specific Function and Ecological Niche (2021), doi:10.2139/ssrn.3813472

Notes. OVERLAP: blk_mollusc_radular_tooth_ribbon, blk_gastropod_rasping_ribbon_on_chitin, blk_collectively_loaded_radular_tooth_rows and blk_advancing_radular_tooth_row_ribbon already give the ribbon-plus-rows structure. The addition is the design rule from measured properties: pair a stiff scratch element and a compliant gather element in one band so loosening and pickup happen in a single pass, and specify tip families by stiffness rather than silhouette, since morphology alone tracked diet inconsistently. Direct fit for the cleaning brief (scrape then collect in one stroke). 'tendon' is listed only because the existing radula ribbon cards use it for row advance - these sources say nothing about drive. No source printed this; print_scale_mm is the band footprint on a fingertip, not a tooth.
