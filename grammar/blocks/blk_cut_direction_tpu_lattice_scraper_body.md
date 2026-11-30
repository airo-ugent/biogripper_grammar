---
id: blk_cut_direction_tpu_lattice_scraper_body
name: Cut-direction TPU lattice scraper body
organism: 'None in the source (Beloshenko et al. 2021 characterises printed flexible-TPU
  lattices and names no organism). My nearest biological model, stated as analogy
  only: load-aligned trabecular (cancellous) bone in a mammal long-bone end (Mammalia),
  whose architecture is remodelled along the habitual principal-stress directions.'
structure: A scraper or brush body whose entire volume is a periodic open-cell architecture
  - either straight-walled hexagonal honeycomb or a gyroid shell - laid out so the
  cell rows run at a chosen angle to the working stroke. Two architecture knobs, cell
  type and cut direction, set the directional stiffness of the body instead of a second
  material or a mechanism.
function: 'Trabecular bone buys stiffness along the load path and light compliance
  across it, from geometry alone. The brick does the same for a wiping or scraping
  element: rigid enough along the scrape stroke not to soften under push, compliant
  normal to the surface so a curved or concave panel is still followed, and springy
  enough to recover between strokes.'
mechanism: 'Beloshenko et al. 2021 loaded flexible-TPU honeycomb and gyroid lattices
  in tension, compression and three-point bending: honeycomb gave 30 % higher rigidity,
  25 % higher strength, 18 % higher plasticity and 42 % higher energy absorption than
  gyroid, while gyroid recovered better (residual strain 46 % vs 31 %, reading the
  parenthesis against the stated order). Honeycomb was also the architecture that
  came out strongly anisotropic in tension and three-point bending, which is what
  makes the lattice cut direction a real design dial; the authors attribute the differences
  to lattice geometry at meso- and macroscopic level and to the role of the pore space.
  For a bristle or scraper brick the rule is therefore: honeycomb where the stroke
  must not soften, gyroid where the array must spring back after every wipe.'
bio_scale_mm:
- 5.0
- 40.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence:
- flexible TPU honeycomb and gyroid lattice coupons tested in tension, compression
  and three-point bending, 'fabricated by 3D printing' - neither process nor filament
  named in the abstract I read, Beloshenko et al. 2021
actuation:
- passive
- host_jaw
parameters:
- name: rigidity_gain_honeycomb_vs_gyroid
  min: 30
  max: 30
  unit: '%'
  note: relative increase reported by Beloshenko et al. 2021 for flexible-TPU honeycomb
    over gyroid
- name: strength_gain_honeycomb_vs_gyroid
  min: 25
  max: 25
  unit: '%'
  note: Beloshenko et al. 2021, same comparison
- name: plasticity_gain_honeycomb_vs_gyroid
  min: 18
  max: 18
  unit: '%'
  note: Beloshenko et al. 2021
- name: energy_absorption_gain_honeycomb_vs_gyroid
  min: 42
  max: 42
  unit: '%'
  note: Beloshenko et al. 2021; the push that a scraper stroke must survive
- name: residual_strain_after_loading
  min: 31
  max: 46
  unit: '%'
  note: the paper's parenthetical is ambiguous - I assign 31 % to gyroid and 46 %
    to honeycomb because it states recovery is better for gyroid; check before using
- name: cut_direction_to_stroke
  min: 0
  max: 90
  unit: deg
  note: the 'lattice cut direction' of the title; the abstract gives no numeric band,
    so 0-90 deg is my proposal for the range a slicer can actually sweep
- name: lattice_unit_cell_size
  min: 4
  max: 6
  unit: mm
  note: not from Beloshenko (no sizes in the abstract); taken from the FFF grid-TPMS
    study by Zhang 2026 as the printable band demonstrated in a TPU lattice at this
    scale
- name: strut_material_youngs_modulus
  min: 14.22
  max: 19.16
  unit: MPa
  note: again from Zhang 2026 (2-3 wt.% MWCNT in TPU filament), given as the material
    modulus the cell walls carry; Beloshenko reports only relative deltas
references:
- doi: 10.3390/polym13172986
  arxiv: null
  title: 'Mechanical Properties of Flexible TPU-Based 3D Printed Lattice Structures:
    Role of Lattice Cut Direction and Architecture'
  year: 2021
  resolved: true
- doi: 10.2139/ssrn.7549782
  arxiv: null
  title: 3D-Printed TPU/MWCNT Grid Lattice Sensors for Wearable and Automated Sensing
    Applications
  year: 2026
  resolved: true
tags:
- scrape
- brush
- wipe
- conform
- stiffen
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: the library already holds printed-TPU lattice bricks - blk_buckling_free_low_density_gyroid_tpu
  (Nace et al. 2021, printed TPU gyroid infill vs PU foam), blk_co_printed_pla_tpu_gyroid_graded_core,
  blk_buckling_honeycomb_bimodal_stiffness (wrist family), blk_auxetic_rib_conforming_contact_liner,
  and the pad_plain lattice substrates blk_heel_pad_compartmented_lattice and blk_paw_pad_trilayer_hydrostatic_cushion.
  What this card adds over those is the head-to-head architecture delta measured in
  a FLEXIBLE TPU (honeycomb stiffer and stronger, gyroid recovering better) plus the
  cut-direction anisotropy - the property a bristle or scraper body actually needs,
  and none of the existing lattice cards quantify recovery versus stiffness trade-off.
  CLASS PROBLEM: the class demands FDM evidence and this source does not state the
  process in the text I had, so fdm_evidence is empty by the no-inference rule; Polymers
  13(17) 2986 is very likely fused-filament TPU and a template author must confirm
  in the methods before this brick claims the class. Doubts: no organism at all (the
  bone analogy is mine, and bio_scale_mm [5, 40] mm is my estimate for a load-carrying
  trabecular block, not a source figure); print_scale_mm [20, 80] mm is my proposal
  for a finger-segment scraper body because the abstract gives no specimen dimensions;
  the abstract reports only percentage improvements, no absolute moduli, no cell sizes
  and no wall thicknesses, so the four gain numbers are unusable for sizing without
  the paper''s tables; and the 46 %/31 % pairing is my reading of an ambiguous parenthesis.'
provenance:
  query: TPU 3D printed lattice brush
  seed: p024
  source: crossref
  worker: p024
  batch: 3
---

# Cut-direction TPU lattice scraper body

Organism: None in the source (Beloshenko et al. 2021 characterises printed flexible-TPU lattices and names no organism). My nearest biological model, stated as analogy only: load-aligned trabecular (cancellous) bone in a mammal long-bone end (Mammalia), whose architecture is remodelled along the habitual principal-stress directions..

Structure. A scraper or brush body whose entire volume is a periodic open-cell architecture - either straight-walled hexagonal honeycomb or a gyroid shell - laid out so the cell rows run at a chosen angle to the working stroke. Two architecture knobs, cell type and cut direction, set the directional stiffness of the body instead of a second material or a mechanism.

Function. Trabecular bone buys stiffness along the load path and light compliance across it, from geometry alone. The brick does the same for a wiping or scraping element: rigid enough along the scrape stroke not to soften under push, compliant normal to the surface so a curved or concave panel is still followed, and springy enough to recover between strokes.

Mechanism. Beloshenko et al. 2021 loaded flexible-TPU honeycomb and gyroid lattices in tension, compression and three-point bending: honeycomb gave 30 % higher rigidity, 25 % higher strength, 18 % higher plasticity and 42 % higher energy absorption than gyroid, while gyroid recovered better (residual strain 46 % vs 31 %, reading the parenthesis against the stated order). Honeycomb was also the architecture that came out strongly anisotropic in tension and three-point bending, which is what makes the lattice cut direction a real design dial; the authors attribute the differences to lattice geometry at meso- and macroscopic level and to the role of the pore space. For a bristle or scraper brick the rule is therefore: honeycomb where the stroke must not soften, gyroid where the array must spring back after every wipe.

Scale: organism 5 to 40 mm; proposed brick 20 to 80 mm.

Other print evidence (not FDM):
- flexible TPU honeycomb and gyroid lattice coupons tested in tension, compression and three-point bending, 'fabricated by 3D printing' - neither process nor filament named in the abstract I read, Beloshenko et al. 2021

References:
- Mechanical Properties of Flexible TPU-Based 3D Printed Lattice Structures: Role of Lattice Cut Direction and Architecture (2021), doi:10.3390/polym13172986
- 3D-Printed TPU/MWCNT Grid Lattice Sensors for Wearable and Automated Sensing Applications (2026), doi:10.2139/ssrn.7549782

Notes. OVERLAP: the library already holds printed-TPU lattice bricks - blk_buckling_free_low_density_gyroid_tpu (Nace et al. 2021, printed TPU gyroid infill vs PU foam), blk_co_printed_pla_tpu_gyroid_graded_core, blk_buckling_honeycomb_bimodal_stiffness (wrist family), blk_auxetic_rib_conforming_contact_liner, and the pad_plain lattice substrates blk_heel_pad_compartmented_lattice and blk_paw_pad_trilayer_hydrostatic_cushion. What this card adds over those is the head-to-head architecture delta measured in a FLEXIBLE TPU (honeycomb stiffer and stronger, gyroid recovering better) plus the cut-direction anisotropy - the property a bristle or scraper body actually needs, and none of the existing lattice cards quantify recovery versus stiffness trade-off. CLASS PROBLEM: the class demands FDM evidence and this source does not state the process in the text I had, so fdm_evidence is empty by the no-inference rule; Polymers 13(17) 2986 is very likely fused-filament TPU and a template author must confirm in the methods before this brick claims the class. Doubts: no organism at all (the bone analogy is mine, and bio_scale_mm [5, 40] mm is my estimate for a load-carrying trabecular block, not a source figure); print_scale_mm [20, 80] mm is my proposal for a finger-segment scraper body because the abstract gives no specimen dimensions; the abstract reports only percentage improvements, no absolute moduli, no cell sizes and no wall thicknesses, so the four gain numbers are unusable for sizing without the paper's tables; and the 46 %/31 % pairing is my reading of an ambiguous parenthesis.
