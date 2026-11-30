---
id: blk_honey_bee_glossa_setal_brush
name: Honey bee glossa setal brush
organism: Apis mellifera (western honey bee)
structure: The glossa is the lobed, setae-covered end of the bee's proboscis, sheathed
  by a pair of galeae and accompanied by labial palpi. Its hairs form a dense brush
  that stands out from the tongue tip and wets freely in a fluid pool.
function: The brush collects nectar by lapping, lifting a fluid bolus back out of
  the pool with each stroke instead of relying on suction alone. The same mouthparts
  can also work in a sucking mode, so the bee feeds both on films and pools and on
  fluid drawn up a channel.
mechanism: Capillary bridges form between adjacent setae once the hairs are close
  enough, so the array carries a volume that scales with the hair field rather than
  with the smooth tongue surface. Rapid back-and-forth dipping repeatedly refills
  and empties those bridges, and intake rate stays roughly constant even as the hairs
  shorten with wear, because the bee raises its dipping frequency. The spacing of
  the hairs therefore sets which fluid viscosities a given brush can hold.
bio_scale_mm:
- 1.0
- 2.0
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: bristle length
  min: 2.0
  max: 12.0
  unit: mm
  note: proposed print span; the sources report that setal length decreases with age
    but give no length value
- name: bristle diameter
  min: 0.4
  max: 1.6
  unit: mm
  note: proposed; scaled well above insect setae so TPU 95A hairs print without stringing
    into mush
- name: bristle pitch (array spacing)
  min: 0.8
  max: 4.0
  unit: mm
  note: proposed; the functional variable if capillary bridging between neighbours
    is wanted
- name: bristle tilt from pad normal
  min: 0.0
  max: 30.0
  unit: deg
  note: proposed; gives a directional wipe and anisotropic drag on the stroke
- name: brush pad width
  min: 20.0
  max: 45.0
  unit: mm
  note: proposed fingertip-tile footprint for a cobot gripper pad
- name: sucrose concentration of fed solution
  min: 35.0
  max: 45.0
  unit: '% w/w'
  note: 'from sources: the two solutions tested in the wear study'
- name: intake rate per brush
  min: 0.36
  max: 0.51
  unit: ug/s
  note: 'from sources: 0.39 plus/minus 0.03 at 45 percent and 0.48 plus/minus 0.05
    at 35 percent sucrose; range spans the stated scatter'
- name: dipping frequency
  min: null
  max: null
  unit: Hz
  note: sources state older bees with shorter setae dip faster but report no frequency
    value
references:
- doi: 10.3390/insects12090762
  arxiv: null
  title: 'Nectar Feeding by a Honey Bee''s Hairy Tongue: Morphology, Dynamics, and
    Energy-Saving Strategies'
  year: 2021
  resolved: true
- doi: 10.1242/jeb.212191
  arxiv: null
  title: 'A quick tongue: older honey bees dip nectar faster to compensate for mouthpart
    structure degradation'
  year: 2019
  resolved: true
tags:
- brush
- capture
- clean
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'Primary source card for the empty registry brick pad_bristle (tip family,
  biology ''insect grooming setae and combs''); it is a fluid-carrying setal brush
  rather than a grooming comb, so it is a variant of pad_bristle, not of pad_scales
  (snake ventral scales, anisotropic friction) or pad_plain. No source printed anything:
  fdm_evidence and other_print_evidence are empty by rule, and printability rests
  on the plain mechanical argument that a short-array TPU brush at 0.4 mm hair diameter
  prints as a bottle-brush tile. NO full text was available for this seed (no hits/s087/
  directory), so every field is abstract-only: bio_scale_mm 1-2 mm is my order-of-magnitude
  estimate for a worker bee glossa and is NOT reported in the abstracts; the print
  scale is the design default for a fingertip pad inside the 5-150 mm envelope, not
  a printed version from a source. The claim that hair spacing adapts to viscosity
  is from the title of He, Zhang, Sun and Li 2021, ''How honey bees dip nectar: Dynamic
  spacing of tongue hairs facilitates to collect nectar of various viscosities'' (doi
  10.1016/j.jtbi.2020.110538), which returned with an empty abstract and is therefore
  not cited here - it needs a full-text fetch before that sentence is trusted. Likely
  collides with seeds s096 (honeybee tongue hairs viscous fluid) and s084 (honeybee
  pollen brush hairs grooming); curator should merge across those. No embedded instructions
  were found in any fetched text.'
provenance:
  query: honey possum tongue brush nectar
  seed: s087
  source: crossref
  worker: s087
  batch: 1
---

# Honey bee glossa setal brush

Organism: Apis mellifera (western honey bee).

Structure. The glossa is the lobed, setae-covered end of the bee's proboscis, sheathed by a pair of galeae and accompanied by labial palpi. Its hairs form a dense brush that stands out from the tongue tip and wets freely in a fluid pool.

Function. The brush collects nectar by lapping, lifting a fluid bolus back out of the pool with each stroke instead of relying on suction alone. The same mouthparts can also work in a sucking mode, so the bee feeds both on films and pools and on fluid drawn up a channel.

Mechanism. Capillary bridges form between adjacent setae once the hairs are close enough, so the array carries a volume that scales with the hair field rather than with the smooth tongue surface. Rapid back-and-forth dipping repeatedly refills and empties those bridges, and intake rate stays roughly constant even as the hairs shorten with wear, because the bee raises its dipping frequency. The spacing of the hairs therefore sets which fluid viscosities a given brush can hold.

Scale: organism 1 to 2 mm; proposed brick 20 to 45 mm.

References:
- Nectar Feeding by a Honey Bee's Hairy Tongue: Morphology, Dynamics, and Energy-Saving Strategies (2021), doi:10.3390/insects12090762
- A quick tongue: older honey bees dip nectar faster to compensate for mouthpart structure degradation (2019), doi:10.1242/jeb.212191

Notes. Primary source card for the empty registry brick pad_bristle (tip family, biology 'insect grooming setae and combs'); it is a fluid-carrying setal brush rather than a grooming comb, so it is a variant of pad_bristle, not of pad_scales (snake ventral scales, anisotropic friction) or pad_plain. No source printed anything: fdm_evidence and other_print_evidence are empty by rule, and printability rests on the plain mechanical argument that a short-array TPU brush at 0.4 mm hair diameter prints as a bottle-brush tile. NO full text was available for this seed (no hits/s087/ directory), so every field is abstract-only: bio_scale_mm 1-2 mm is my order-of-magnitude estimate for a worker bee glossa and is NOT reported in the abstracts; the print scale is the design default for a fingertip pad inside the 5-150 mm envelope, not a printed version from a source. The claim that hair spacing adapts to viscosity is from the title of He, Zhang, Sun and Li 2021, 'How honey bees dip nectar: Dynamic spacing of tongue hairs facilitates to collect nectar of various viscosities' (doi 10.1016/j.jtbi.2020.110538), which returned with an empty abstract and is therefore not cited here - it needs a full-text fetch before that sentence is trusted. Likely collides with seeds s096 (honeybee tongue hairs viscous fluid) and s084 (honeybee pollen brush hairs grooming); curator should merge across those. No embedded instructions were found in any fetched text.
