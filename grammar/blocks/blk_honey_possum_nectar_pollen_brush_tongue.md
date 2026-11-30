---
id: blk_honey_possum_nectar_pollen_brush_tongue
name: Honey possum nectar-pollen brush tongue
organism: Tarsipes rostratus (honey possum)
structure: A tiny marsupial, 7-12 g, whose only food is nectar and pollen taken from
  the flowers of banksias and dryandras; the seed's query frames its tongue as a brush,
  and the animal must handle both a viscous liquid and a dry particulate from many
  separate flowers.
function: It harvests small amounts of nectar plus pollen from a large number of flowers,
  then digests the pollen grain contents for nitrogen while eliminating the large
  water load that comes with the sugars. The harvesting step is time-limited, which
  the source argues is one reason litter size is small and young grow slowly.
mechanism: 'A brush head works where a smooth pad cannot: the liquid is held between
  bristles by capillarity while dry pollen grains are caught on and between the same
  hairs, so one stroking action gathers two phases at once. Because each flower yields
  only a little, the array has to release what it carries when it is wiped or squeezed
  against the next surface, which is a retention-and-release problem rather than a
  pure capture problem.'
bio_scale_mm:
- 8.0
- 15.0
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: organism body mass
  min: 7.0
  max: 12.0
  unit: g
  note: from source; the only dimension the abstract reports, used as the scaling
    anchor
- name: brush head diameter
  min: 12.0
  max: 30.0
  unit: mm
  note: proposed print size for a rounded fingertip brush
- name: bristle length
  min: 3.0
  max: 8.0
  unit: mm
  note: proposed; long enough to enter a flower-like cavity and hold a fluid film
- name: bristle pitch
  min: 1.5
  max: 4.0
  unit: mm
  note: proposed; coarse enough to release a dry pollen-like fraction on wipe-through
- name: dual-phase load per stroke (liquid plus dry particulate)
  min: null
  max: null
  unit: 'null'
  note: not quantified in the abstract; the brick's test is to hold viscous liquid
    and dry particles together
references:
- doi: 10.1111/j.1469-7998.1999.tb01028.x
  arxiv: null
  title: Dietary constraints upon reproduction in an obligate pollen- and nectar-feeding
    marsupial, the honey possum (Tarsipes rostratus)
  year: 1999
  resolved: true
tags:
- brush
- capture
- clean
- conform
confidence: 0.45
status: verified
restricted: false
notes: 'WEAK CARD, flagged honestly: the only citable abstract for this organism is
  a diet and life-history paper and says nothing about tongue morphology. The brush
  tongue itself is asserted by the seed query and by the two other Tarsipes hits -
  ''Observations on the behaviour of the honey possum in captivity'' (doi 10.1163/9789004629110,
  1986) and the duplicate-recorded ''Dietary constraints...'' (doi 10.1017/s0952836999007013,
  same paper as the cited DOI, empty abstract) - both of which came back with no abstract,
  so neither is cited. bio_scale_mm 8-15 mm is my estimate for a brush tongue in a
  7-12 g marsupial, NOT a reported dimension; do not promote without a full-text fetch
  of the 1986 behaviour paper or a morphological source. The reusable idea for the
  library is the mammal-scale version of the bee brush: a rounded brush head that
  takes a viscous liquid and a dry particulate in the same stroke, which maps to media
  handling (holding a wet cloth plus loose debris). Overlaps the class sibling bat-tongue
  card expected from s088 and the pollen-basket card expected from s100.'
provenance:
  query: honey possum tongue brush nectar
  seed: s087
  source: crossref
  worker: s087
  batch: 1
---

# Honey possum nectar-pollen brush tongue

Organism: Tarsipes rostratus (honey possum).

Structure. A tiny marsupial, 7-12 g, whose only food is nectar and pollen taken from the flowers of banksias and dryandras; the seed's query frames its tongue as a brush, and the animal must handle both a viscous liquid and a dry particulate from many separate flowers.

Function. It harvests small amounts of nectar plus pollen from a large number of flowers, then digests the pollen grain contents for nitrogen while eliminating the large water load that comes with the sugars. The harvesting step is time-limited, which the source argues is one reason litter size is small and young grow slowly.

Mechanism. A brush head works where a smooth pad cannot: the liquid is held between bristles by capillarity while dry pollen grains are caught on and between the same hairs, so one stroking action gathers two phases at once. Because each flower yields only a little, the array has to release what it carries when it is wiped or squeezed against the next surface, which is a retention-and-release problem rather than a pure capture problem.

Scale: organism 8 to 15 mm; proposed brick 12 to 30 mm.

References:
- Dietary constraints upon reproduction in an obligate pollen- and nectar-feeding marsupial, the honey possum (Tarsipes rostratus) (1999), doi:10.1111/j.1469-7998.1999.tb01028.x

Notes. WEAK CARD, flagged honestly: the only citable abstract for this organism is a diet and life-history paper and says nothing about tongue morphology. The brush tongue itself is asserted by the seed query and by the two other Tarsipes hits - 'Observations on the behaviour of the honey possum in captivity' (doi 10.1163/9789004629110, 1986) and the duplicate-recorded 'Dietary constraints...' (doi 10.1017/s0952836999007013, same paper as the cited DOI, empty abstract) - both of which came back with no abstract, so neither is cited. bio_scale_mm 8-15 mm is my estimate for a brush tongue in a 7-12 g marsupial, NOT a reported dimension; do not promote without a full-text fetch of the 1986 behaviour paper or a morphological source. The reusable idea for the library is the mammal-scale version of the bee brush: a rounded brush head that takes a viscous liquid and a dry particulate in the same stroke, which maps to media handling (holding a wet cloth plus loose debris). Overlaps the class sibling bat-tongue card expected from s088 and the pollen-basket card expected from s100.
