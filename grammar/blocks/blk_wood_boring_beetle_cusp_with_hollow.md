---
id: blk_wood_boring_beetle_cusp_with_hollow
name: Wood-boring beetle cusp with hollow shank
organism: Xylotrechus quadripes (coffee wood stem borer, Cerambycidae), larval mandible
structure: A strongly curved larval mandible ending in a highly sharp cusp, with cuticle
  hardness locally raised at the tip by zinc enrichment and a hollow section through
  the shank; material properties are graded between tip, intermediate and base regions.
function: 'The hatchling lives inside hardwood and bores continuously, so the mandible
  must fracture wood and then produce chips small enough to swallow and digest. Shape
  is therefore doing two jobs at once: starting the crack and sizing the fragment.'
mechanism: 'A hard, very fine cusp concentrates contact stress to initiate fracture
  in the wood, and a fracture-mechanics scaling model makes the mandible shape the
  control on achievable chip size. Finite-element analysis using the graded tip/intermediate/base
  properties puts the highest stresses in the tip region, falling to significantly
  lower values at the start of the hollow section: making the shank hollow sheds bending
  stress at the mandibular base without compromising structural integrity. Net effect
  is a stiff, hard, sacrificial point carried on a light hollow beam.'
bio_scale_mm:
- 0.3
- 1.5
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hollow_wall_mm
  min: 0.8
  max: 2.4
  unit: mm
  note: PROPOSED; keeps to the library's printed thin-wall band (vertebra wall_mm
    0.8..3, pad_core wall_mm 0.8..1.6). The biological hollow section's wall thickness
    is not given in the abstract.
- name: lumen_mm
  min: 1
  max: 4
  unit: mm
  note: 'PROPOSED: hollow core behind the cusp, doubling as a chip/debris channel
    out of an inside corner.'
- name: cusp_wedge_angle_deg
  min: 15
  max: 35
  unit: deg
  note: PROPOSED; source says only 'highly sharp cusp edge', no angle.
- name: hard_tip_len_mm
  min: 1
  max: 4
  unit: mm
  note: PROPOSED length of the hardened zone (printed as a PETG/PLA cusp or a dense
    multi-perimeter cap against a TPU shank); corresponds to the Zn-enhanced tip region.
- name: chip_size_mm
  min: null
  max: null
  unit: mm
  note: 'NOT REPORTED but it is the design target: the scaling model makes mandible
    shape set chip size. For a gripper this maps to the fragment/debris size a scraper
    can clear without jamming.'
- name: tip_protrusion_mm
  min: 2
  max: 6
  unit: mm
  note: 'PROPOSED: how far the cusp stands past the finger face, i.e. corner reach.'
references:
- doi: 10.1101/568089
  arxiv: null
  title: Mechanics of wood boring by beetle mandibles
  year: 2019
  resolved: true
- doi: 10.1016/j.jmbbm.2020.104027
  arxiv: null
  title: Cutting mechanics of wood by beetle larval mandibles
  year: 2020
  resolved: true
tags:
- scrape
- reach
- clean
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: sits in the same wedge-tip family as tip_nail_scoop (protrusion_mm
  0.5..6, wedge_deg 10..45) but adds the hollow-shank load path and a chip-size design
  target that no existing brick carries. Best fit in this batch for the inside-corner
  wedge tip: a narrow cusp on a hollow beam can enter an internal corner, scrape a
  hard deposit, and pass the chips back through its own lumen instead of packing them
  in the corner. ABSTRACT ONLY for both entries - I read the 2019 bioRxiv abstract
  in my hits (it names the species, the zinc-enhanced tip hardness, the FEM stress
  drop at the start of the hollow section and the chip-size scaling model) and the
  2020 JMBBM record''s abstract field was EMPTY in the hits file, so I cite the journal
  DOI here as the published version of the same study and all content claims rest
  on the 2019 preprint abstract. No quantitative values (no hardness, wall thickness,
  chip size, or mandible length) are given in what I could read; bio_scale_mm 0.3-1.5
  mm is my inference for a cerambycid larval mandible and is NOT reported. FDM EVIDENCE:
  none. Confidence 0.6 because a hollow thin-wall wedge with a hard cap is squarely
  within multi-material FDM, and its stress relief is a real, testable claim (a loaded-cantilever
  print-and-break comparison of solid vs hollow shank).'
provenance:
  query: insect mandible cutting edge wear
  seed: k020
  source: openalex
  worker: k020
  batch: 4
---

# Wood-boring beetle cusp with hollow shank

Organism: Xylotrechus quadripes (coffee wood stem borer, Cerambycidae), larval mandible.

Structure. A strongly curved larval mandible ending in a highly sharp cusp, with cuticle hardness locally raised at the tip by zinc enrichment and a hollow section through the shank; material properties are graded between tip, intermediate and base regions.

Function. The hatchling lives inside hardwood and bores continuously, so the mandible must fracture wood and then produce chips small enough to swallow and digest. Shape is therefore doing two jobs at once: starting the crack and sizing the fragment.

Mechanism. A hard, very fine cusp concentrates contact stress to initiate fracture in the wood, and a fracture-mechanics scaling model makes the mandible shape the control on achievable chip size. Finite-element analysis using the graded tip/intermediate/base properties puts the highest stresses in the tip region, falling to significantly lower values at the start of the hollow section: making the shank hollow sheds bending stress at the mandibular base without compromising structural integrity. Net effect is a stiff, hard, sacrificial point carried on a light hollow beam.

Scale: organism 0.3 to 1.5 mm; proposed brick 15 to 45 mm.

References:
- Mechanics of wood boring by beetle mandibles (2019), doi:10.1101/568089
- Cutting mechanics of wood by beetle larval mandibles (2020), doi:10.1016/j.jmbbm.2020.104027

Notes. OVERLAP: sits in the same wedge-tip family as tip_nail_scoop (protrusion_mm 0.5..6, wedge_deg 10..45) but adds the hollow-shank load path and a chip-size design target that no existing brick carries. Best fit in this batch for the inside-corner wedge tip: a narrow cusp on a hollow beam can enter an internal corner, scrape a hard deposit, and pass the chips back through its own lumen instead of packing them in the corner. ABSTRACT ONLY for both entries - I read the 2019 bioRxiv abstract in my hits (it names the species, the zinc-enhanced tip hardness, the FEM stress drop at the start of the hollow section and the chip-size scaling model) and the 2020 JMBBM record's abstract field was EMPTY in the hits file, so I cite the journal DOI here as the published version of the same study and all content claims rest on the 2019 preprint abstract. No quantitative values (no hardness, wall thickness, chip size, or mandible length) are given in what I could read; bio_scale_mm 0.3-1.5 mm is my inference for a cerambycid larval mandible and is NOT reported. FDM EVIDENCE: none. Confidence 0.6 because a hollow thin-wall wedge with a hard cap is squarely within multi-material FDM, and its stress relief is a real, testable claim (a loaded-cantilever print-and-break comparison of solid vs hollow shank).
