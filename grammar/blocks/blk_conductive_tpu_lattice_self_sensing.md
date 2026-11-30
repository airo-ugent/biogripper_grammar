---
id: blk_conductive_tpu_lattice_self_sensing
name: Conductive TPU lattice self-sensing brush body
organism: 'None in the source (Zhang 2026 is an FFF materials study of TPU/MWCNT lattices
  for piezoresistive sensing). My nearest biological model, stated as analogy only:
  a mammalian glabrous fingertip or palmar pad whose soft interior both carries the
  contact load and reports it (Mammalia) - the same division of labour the library
  already holds as pad_pocket and blk_human_palmar_pad_with_foam_core.'
structure: 'An open-cell lattice printed by fused filament fabrication from a conductive
  thermoplastic polyurethane filament loaded with 2, 3 or 4 wt.% multiwall carbon
  nanotubes, in the source a grid triply periodic minimal-surface (TPMS) architecture
  with 4, 5 and 6 mm unit cells. The load-bearing body is itself the strain gauge:
  no separate sensor, no potting, only readout leads.'
function: A pad tells the animal how hard it is pressing without anything added to
  it. The printed equivalent lets a brush, scraper or wiping body report its own compression
  through the wall resistance, so the gripper can distinguish a lightly brushed surface
  from a loaded scrape and can notice when the array has taken a permanent set.
mechanism: 'Conduction runs through the MWCNT network formed inside the TPU; compressing
  the lattice changes cell-wall contact area and hence resistance, so the piezoresistive
  response depends on both the lattice geometry and the filler concentration, with
  stable compression sensing reported over repeated loading. Stiffness and stretch
  trade off along the filler series: Young''s modulus rose from 14.22 MPa at 2 wt.%
  to 19.16 MPa at 3 wt.% and held at 18.89 MPa at 4 wt.%, while elongation at break
  fell from 660 % to 503 %. The most balanced configuration was 2 wt.% MWCNT in a
  5 mm unit cell - gauge factor 1.24, hysteresis 8.17 %, reliable over 100 loading
  cycles - and the authors built it into a wireless printed midsole carrying four
  sensors.'
bio_scale_mm:
- 8.0
- 30.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence:
- grid TPMS lattices with 4, 5 and 6 mm unit cells, plus a wireless four-sensor smart
  midsole, printed by fused filament fabrication from conductive TPU/MWCNT nanocomposite
  filament at 2, 3 and 4 wt.% MWCNT, Zhang 2026
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: unit_cell_size
  min: 4
  max: 6
  unit: mm
  note: swept by Zhang 2026; 5 mm gave the best-balanced sensing with 2 wt.% filler
- name: mwcnt_loading
  min: 2
  max: 4
  unit: wt%
  note: conductive filler in the TPU filament; 2 wt.% was the sensing sweet spot,
    higher loadings raise stiffness and cut stretch
- name: youngs_modulus
  min: 14.22
  max: 19.16
  unit: MPa
  note: solid-material modulus versus filler content (18.89 MPa at 4 wt.%); the lattice
    modulus sits well below this
- name: elongation_at_break
  min: 503
  max: 660
  unit: '%'
  note: falls as filler rises - the stiffness-versus-flexibility trade-off that limits
    how far a bristle root may strain
- name: gauge_factor
  min: 1.21
  max: 1.27
  unit: '-'
  note: 1.24 +/- 0.03 for the 2 wt.% / 5 mm cell combination
- name: hysteresis
  min: 7.43
  max: 8.91
  unit: '%'
  note: 8.17 +/- 0.74 %; sets how much a compressed brush body misreads on the return
    stroke
- name: demonstrated_cycling
  min: 100
  max: 100
  unit: cycles
  note: cyclic compression stability reported by the source - far short of a wiping
    duty cycle, so treat as a lower bound only
- name: lattice_architecture
  min: null
  max: null
  unit: '-'
  note: grid TPMS in the source; no numeric range, recorded because the abstract attributes
    sensing performance jointly to geometry and filler
references:
- doi: 10.2139/ssrn.7549782
  arxiv: null
  title: 3D-Printed TPU/MWCNT Grid Lattice Sensors for Wearable and Automated Sensing
    Applications
  year: 2026
  resolved: true
tags:
- brush
- wipe
- conform
- clean
confidence: 0.7
status: parked
restricted: false
notes: 'This is the only hit in the seed that states fused filament fabrication outright,
  so it is where the class''s FDM evidence has to come from. OVERLAP: blk_carbon_loaded_tpu_self_sensing_flexure
  and blk_carbon_filled_tpu_tunable_compliant already hold carbon-loaded printable
  self-sensing TPU, and pad_pocket already holds sensing behind a compliant pad (Hall
  taxels, blk_human_palmar_pad_with_foam_core). What this card adds that those lack
  is the quantitative FFF band - filler wt.% against modulus against elongation, the
  unit-cell dial, and the two numbers that decide whether a cyclically compressed
  brick reads repeatably (hysteresis 8.17 %, 100 cycles) - plus the demonstration
  that a grid-TPMS lattice in TPU survives that cycling. CLASS FIT: no bristle, hook
  or scraper is printed here; it is a compliant self-sensing body, so I would route
  it to ''TPU and PETG compliant elements'' or to pad_pocket rather than promote it
  inside the bristle class. DOUBTS: the reference is an SSRN working paper (single
  author, 2026, zero citations) and therefore unrefereed; the application is plantar
  loading in a midsole, not a gripper; nothing in the source measures wear, abrasion
  or contact friction, which is what a brush brick actually lives or dies by. bio_scale_mm
  [8, 30] mm is my own estimate for a mammalian fingertip/palmar pad and print_scale_mm
  [20, 80] mm my proposal for a pad body - the only printed article in the source
  is a foot-length midsole. Carrying over the unit cell is the real constraint: at
  20 mm a brick gets three to five 5 mm cells across, so either the cell shrinks below
  the demonstrated 4 mm floor or the brick stays near the top of the band.'
provenance:
  query: TPU 3D printed lattice brush
  seed: p024
  source: crossref
  worker: p024
  batch: 3
---

# Conductive TPU lattice self-sensing brush body

Organism: None in the source (Zhang 2026 is an FFF materials study of TPU/MWCNT lattices for piezoresistive sensing). My nearest biological model, stated as analogy only: a mammalian glabrous fingertip or palmar pad whose soft interior both carries the contact load and reports it (Mammalia) - the same division of labour the library already holds as pad_pocket and blk_human_palmar_pad_with_foam_core..

Structure. An open-cell lattice printed by fused filament fabrication from a conductive thermoplastic polyurethane filament loaded with 2, 3 or 4 wt.% multiwall carbon nanotubes, in the source a grid triply periodic minimal-surface (TPMS) architecture with 4, 5 and 6 mm unit cells. The load-bearing body is itself the strain gauge: no separate sensor, no potting, only readout leads.

Function. A pad tells the animal how hard it is pressing without anything added to it. The printed equivalent lets a brush, scraper or wiping body report its own compression through the wall resistance, so the gripper can distinguish a lightly brushed surface from a loaded scrape and can notice when the array has taken a permanent set.

Mechanism. Conduction runs through the MWCNT network formed inside the TPU; compressing the lattice changes cell-wall contact area and hence resistance, so the piezoresistive response depends on both the lattice geometry and the filler concentration, with stable compression sensing reported over repeated loading. Stiffness and stretch trade off along the filler series: Young's modulus rose from 14.22 MPa at 2 wt.% to 19.16 MPa at 3 wt.% and held at 18.89 MPa at 4 wt.%, while elongation at break fell from 660 % to 503 %. The most balanced configuration was 2 wt.% MWCNT in a 5 mm unit cell - gauge factor 1.24, hysteresis 8.17 %, reliable over 100 loading cycles - and the authors built it into a wireless printed midsole carrying four sensors.

Scale: organism 8 to 30 mm; proposed brick 20 to 80 mm.

FDM evidence:
- grid TPMS lattices with 4, 5 and 6 mm unit cells, plus a wireless four-sensor smart midsole, printed by fused filament fabrication from conductive TPU/MWCNT nanocomposite filament at 2, 3 and 4 wt.% MWCNT, Zhang 2026

References:
- 3D-Printed TPU/MWCNT Grid Lattice Sensors for Wearable and Automated Sensing Applications (2026), doi:10.2139/ssrn.7549782

Notes. This is the only hit in the seed that states fused filament fabrication outright, so it is where the class's FDM evidence has to come from. OVERLAP: blk_carbon_loaded_tpu_self_sensing_flexure and blk_carbon_filled_tpu_tunable_compliant already hold carbon-loaded printable self-sensing TPU, and pad_pocket already holds sensing behind a compliant pad (Hall taxels, blk_human_palmar_pad_with_foam_core). What this card adds that those lack is the quantitative FFF band - filler wt.% against modulus against elongation, the unit-cell dial, and the two numbers that decide whether a cyclically compressed brick reads repeatably (hysteresis 8.17 %, 100 cycles) - plus the demonstration that a grid-TPMS lattice in TPU survives that cycling. CLASS FIT: no bristle, hook or scraper is printed here; it is a compliant self-sensing body, so I would route it to 'TPU and PETG compliant elements' or to pad_pocket rather than promote it inside the bristle class. DOUBTS: the reference is an SSRN working paper (single author, 2026, zero citations) and therefore unrefereed; the application is plantar loading in a midsole, not a gripper; nothing in the source measures wear, abrasion or contact friction, which is what a brush brick actually lives or dies by. bio_scale_mm [8, 30] mm is my own estimate for a mammalian fingertip/palmar pad and print_scale_mm [20, 80] mm my proposal for a pad body - the only printed article in the source is a foot-length midsole. Carrying over the unit cell is the real constraint: at 20 mm a brick gets three to five 5 mm cells across, so either the cell shrinks below the demonstrated 4 mm floor or the brick stays near the top of the band.
