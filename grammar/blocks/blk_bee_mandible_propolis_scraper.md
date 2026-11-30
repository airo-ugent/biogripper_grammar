---
id: blk_bee_mandible_propolis_scraper
name: Bee mandible propolis scraper
organism: Apis mellifera (worker honeybee)
structure: 'A spoon-shaped mandible that operates transversely: concave and ridged
  medial surface carrying a scale-like micro-pattern, a sharp edge on one side and
  a hairy edge on the other, and in fresh specimens coated with a seemingly fluid
  substance that washing partly removes.'
function: Bites resin off buds, shapes and smooths propolis onto hive walls, cuts
  brood cell caps and models wax - all with a surface that must not stay glued to
  a strong adhesive. Worker and queen mandibles differ in shape, so the spoon form
  is task-specific.
mechanism: 'Low adhesion comes mainly from the fluid layer, which makes the resin
  fail cohesively inside itself instead of at the interface: washed mandibles showed
  higher propolis adhesion than fresh unwashed ones. The scale-like pattern alone
  had no directly measured anti-adhesive effect in first results, so this is chemistry-and-interface,
  not topography. Functionally the tip is a scraper: a spoon blade with a hard leading
  edge that lifts a cured film and a bristled trailing edge that wipes what it lifts,
  which is how bees also shed pollen and resin forward toward the carrying basket.'
bio_scale_mm:
- 0.2
- 1.5
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: blade width
  min: 25
  max: 70
  unit: mm
  note: 'proposed scraper tip; the biological organ is sub-millimetre (figure scale
    bars: 200 um medial surface, 1 mm head, 500 um contact field)'
- name: leading edge radius
  min: 0.2
  max: 1.0
  unit: mm
  note: printable floor for a 'sharp' FDM edge; a bee's edge is finer than a nozzle
    can draw
- name: rake angle
  min: 20
  max: 60
  unit: deg
  note: proposed; biological mandibles work transversely and the spoon shape is the
    guide
- name: target interfacial adhesion
  min: null
  max: 1.0
  unit: J/m^2
  note: propolis on fresh mandibles measured about 1 J/m2, significantly below five
    technical materials (Saccardi 2022)
- name: normal load
  min: null
  max: 0.005
  unit: N
  note: tests loaded to 5 mN to mimic the force bees apply when handling propolis
    (Saccardi 2022); a robot scraper runs orders of magnitude above this, so the value
    is a biological bound only
- name: trailing bristle edge height
  min: 2
  max: 8
  unit: mm
  note: proposed; the mandible's hairy edge is this card's only bristle feature and
    the reason it sits in a bristle-class seed
- name: surface micro-pattern pitch
  min: null
  max: null
  unit: null
  note: a scale-like pattern was found but first results suggested no direct effect
    on adhesion - do not spend print resolution copying it
- name: release layer
  min: null
  max: null
  unit: null
  note: the effective anti-stick agent is a fluid secretion, not reproducible in FDM;
    substitute a low-energy coating or a wetted surface
references:
- doi: 10.3762/bjnano.13.84
  arxiv: null
  title: Interaction between honeybee mandibles and propolis
  year: 2022
  resolved: true
tags:
- scrape
- clean
- wipe
confidence: 0.6
status: verified
restricted: false
notes: 'Class fit is scraping-and-wiping organs (and adhesion-without-vacuum in the
  anti-adhesive sense), kept in this bristle seed because the hairy mandibular edge
  and the mandible -> foreleg -> midleg -> basket transfer chain are what make the
  comb cards work as a system. Overlaps pad_scales on ''surface pattern reduces adhesion'',
  but with the OPPOSITE null result: the scale-like pattern here had no measured direct
  effect, and the winning strategy was a fluid layer - worth recording so nobody prints
  a bee-sized scale pattern expecting a benefit. Only the abstract, introduction and
  methods of Saccardi 2022 fell inside the 20,000-character fetch, so reported values
  are those the paper states there; I read no result numbers beyond adhesion energy
  and test load. The paper''s own wording is hedged (''First results suggested that
  the surface pattern does do not have a direct effect'', sic) and confidence here
  reflects the biomimetic claim being top-down rather than a printed demonstration.
  No printed version reported. No embedded instructions found.'
provenance:
  query: honeybee pollen brush hairs grooming
  seed: s084
  source: openalex
  worker: s084
  batch: 1
---

# Bee mandible propolis scraper

Organism: Apis mellifera (worker honeybee).

Structure. A spoon-shaped mandible that operates transversely: concave and ridged medial surface carrying a scale-like micro-pattern, a sharp edge on one side and a hairy edge on the other, and in fresh specimens coated with a seemingly fluid substance that washing partly removes.

Function. Bites resin off buds, shapes and smooths propolis onto hive walls, cuts brood cell caps and models wax - all with a surface that must not stay glued to a strong adhesive. Worker and queen mandibles differ in shape, so the spoon form is task-specific.

Mechanism. Low adhesion comes mainly from the fluid layer, which makes the resin fail cohesively inside itself instead of at the interface: washed mandibles showed higher propolis adhesion than fresh unwashed ones. The scale-like pattern alone had no directly measured anti-adhesive effect in first results, so this is chemistry-and-interface, not topography. Functionally the tip is a scraper: a spoon blade with a hard leading edge that lifts a cured film and a bristled trailing edge that wipes what it lifts, which is how bees also shed pollen and resin forward toward the carrying basket.

Scale: organism 0.2 to 1.5 mm; proposed brick 40 to 90 mm.

References:
- Interaction between honeybee mandibles and propolis (2022), doi:10.3762/bjnano.13.84

Notes. Class fit is scraping-and-wiping organs (and adhesion-without-vacuum in the anti-adhesive sense), kept in this bristle seed because the hairy mandibular edge and the mandible -> foreleg -> midleg -> basket transfer chain are what make the comb cards work as a system. Overlaps pad_scales on 'surface pattern reduces adhesion', but with the OPPOSITE null result: the scale-like pattern here had no measured direct effect, and the winning strategy was a fluid layer - worth recording so nobody prints a bee-sized scale pattern expecting a benefit. Only the abstract, introduction and methods of Saccardi 2022 fell inside the 20,000-character fetch, so reported values are those the paper states there; I read no result numbers beyond adhesion energy and test load. The paper's own wording is hedged ('First results suggested that the surface pattern does do not have a direct effect', sic) and confidence here reflects the biomimetic claim being top-down rather than a printed demonstration. No printed version reported. No embedded instructions found.
