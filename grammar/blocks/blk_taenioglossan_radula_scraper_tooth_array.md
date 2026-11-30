---
id: blk_taenioglossan_radula_scraper_tooth_array
name: Taenioglossan radula scraper tooth array
organism: Spekia zonata (thiarid river snail), radular central and marginal tooth
  rows
structure: 'A chitinous ribbon carrying transverse rows of small cutting elements
  of two shapes on every row: slender central teeth and stouter marginal teeth, each
  a cusp carried on a curved stylus. The rows sit at fixed pitch in one membrane and
  are renewed from a posterior building zone.'
function: Rasps material off hard and semi-rigid substrate (algae on rock, sand-covered
  or plant surfaces) and feeds the loosened particles into the mouth; marginal rows
  do the bulk of the removal.
mechanism: 'Tooth stiffness comes from geometry, not material: with resin, array layout
  and boundary conditions held constant, the marginal shapes were stiffer in bending
  and removed more agarose than the central shapes in every variant. Removal tracked
  how many teeth were actually engaged rather than the work put in, so stiffening
  the substrate raised the work without raising the yield.'
bio_scale_mm:
- 0.1
- 5.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Biomimetic central and marginal radular tooth arrays, four cusp and four stylus
  variants each, stereolithography (SLA) photopolymer resin, Krings 2026
actuation:
- passive
- host_jaw
- servo
parameters:
- name: tooth_type
  min: null
  max: null
  unit: null
  note: central vs marginal taenioglossan shape; marginal geometries were stiffer
    and removed more substrate in all variants
- name: geometry_variants_per_tooth_type
  min: 4
  max: 4
  unit: count
  note: source varied cusp geometry in four variants and stylus geometry in four variants
    per tooth type
- name: test_substrate_stiffness
  min: 0.4
  max: 0.8
  unit: wt% agarose
  note: the two substrate stiffness levels of the pull-through assay; proxy for soft
    vs caked deposit
- name: tooth_height_mm
  min: 2.0
  max: 6.0
  unit: mm
  note: proposed for FDM; biological teeth are near 0.1 mm (Krings 2022 SEM scale
    bars), so the print is 30-60x larger
- name: tooth_pitch_mm
  min: 1.5
  max: 4.0
  unit: mm
  note: proposed; array pitch is not reported in the abstract, source only states
    it was held constant
- name: row_count
  min: 2
  max: 6
  unit: rows
  note: proposed; several transverse rows so worn or overloaded teeth hand load to
    neighbours
- name: stylus_wall_mm
  min: 0.8
  max: 1.6
  unit: mm
  note: proposed; lower bound is the practical FDM single-wall feature for a 0.4 mm
    nozzle
- name: engaged_tooth_fraction
  min: null
  max: null
  unit: null
  note: the performance variable the source isolates (active engagement vs work input);
    no number given in the abstract
references:
- doi: 10.3390/biomimetics11040246
  arxiv: null
  title: Tooth Shape Controls Stiffness and Food Collection Efficiency in Biomimetic
    Radular Teeth
  year: 2026
  resolved: true
- doi: 10.1038/s41598-021-02102-8
  arxiv: null
  title: Finite element analysis relating shape, material properties, and dimensions
    of taenioglossan radular teeth with trophic specialisations in Paludomidae (Gastropoda)
  year: 2021
  resolved: true
tags:
- scrape
- clean
- conform
- brush
confidence: 0.55
status: verified
restricted: false
notes: 'MEASURED/REPORTED: two tooth types x 4 cusp + 4 stylus variants; array configuration,
  material and boundary conditions constant; tooth stiffness quantified in bending
  as load-induced height reduction; controlled pull-through assay in 0.4% and 0.8%
  agarose with continuous force recording and removed mass; marginal geometries stiffer
  and consistently removed more substrate than central variants; work rose substantially
  in the stiffer gel but removal did not scale with it and declined for central teeth;
  performance correlated with active engagement rather than work alone. The companion
  FEA study (same group, Spekia zonata, Lavigeria grandis, Cleopatra johnstoni, Bridouxia
  grandidieriana) reports that smaller radulae take more stress and strain than larger
  ones when each tooth carries the same force, and that shape alone does not explain
  it. PRINT GATE: the only printed evidence in this seed is stereolithography resin,
  no FDM/FFF build appears in any hit, so this card''s class gate is unmet and needs
  an FDM replication before it counts as printed. Print scale 15-40 mm = a fingertip
  scraper strip spanning a cobot pad, ~30-60x over the biological tooth because a
  0.1 mm tooth cannot be printed in filament. OVERLAP: restates no existing brick,
  but sits between pad_bristle (small compliant elements on a backing) and tip_nail_scoop
  (slanted hard lip); it adds the one thing neither has, a material-removal measurement
  against tooth geometry. ABSTRACT ONLY (no text file in this batch), so removed masses,
  pull forces and tooth dimensions could not be recorded. No embedded instructions
  in the fetched texts.'
provenance:
  query: molluscan radula scraping mechanics
  seed: k018
  source: openalex
  worker: k018
  batch: 4
---

# Taenioglossan radula scraper tooth array

Organism: Spekia zonata (thiarid river snail), radular central and marginal tooth rows.

Structure. A chitinous ribbon carrying transverse rows of small cutting elements of two shapes on every row: slender central teeth and stouter marginal teeth, each a cusp carried on a curved stylus. The rows sit at fixed pitch in one membrane and are renewed from a posterior building zone.

Function. Rasps material off hard and semi-rigid substrate (algae on rock, sand-covered or plant surfaces) and feeds the loosened particles into the mouth; marginal rows do the bulk of the removal.

Mechanism. Tooth stiffness comes from geometry, not material: with resin, array layout and boundary conditions held constant, the marginal shapes were stiffer in bending and removed more agarose than the central shapes in every variant. Removal tracked how many teeth were actually engaged rather than the work put in, so stiffening the substrate raised the work without raising the yield.

Scale: organism 0.1 to 5 mm; proposed brick 15 to 40 mm.

Other print evidence (not FDM):
- Biomimetic central and marginal radular tooth arrays, four cusp and four stylus variants each, stereolithography (SLA) photopolymer resin, Krings 2026

References:
- Tooth Shape Controls Stiffness and Food Collection Efficiency in Biomimetic Radular Teeth (2026), doi:10.3390/biomimetics11040246
- Finite element analysis relating shape, material properties, and dimensions of taenioglossan radular teeth with trophic specialisations in Paludomidae (Gastropoda) (2021), doi:10.1038/s41598-021-02102-8

Notes. MEASURED/REPORTED: two tooth types x 4 cusp + 4 stylus variants; array configuration, material and boundary conditions constant; tooth stiffness quantified in bending as load-induced height reduction; controlled pull-through assay in 0.4% and 0.8% agarose with continuous force recording and removed mass; marginal geometries stiffer and consistently removed more substrate than central variants; work rose substantially in the stiffer gel but removal did not scale with it and declined for central teeth; performance correlated with active engagement rather than work alone. The companion FEA study (same group, Spekia zonata, Lavigeria grandis, Cleopatra johnstoni, Bridouxia grandidieriana) reports that smaller radulae take more stress and strain than larger ones when each tooth carries the same force, and that shape alone does not explain it. PRINT GATE: the only printed evidence in this seed is stereolithography resin, no FDM/FFF build appears in any hit, so this card's class gate is unmet and needs an FDM replication before it counts as printed. Print scale 15-40 mm = a fingertip scraper strip spanning a cobot pad, ~30-60x over the biological tooth because a 0.1 mm tooth cannot be printed in filament. OVERLAP: restates no existing brick, but sits between pad_bristle (small compliant elements on a backing) and tip_nail_scoop (slanted hard lip); it adds the one thing neither has, a material-removal measurement against tooth geometry. ABSTRACT ONLY (no text file in this batch), so removed masses, pull forces and tooth dimensions could not be recorded. No embedded instructions in the fetched texts.
