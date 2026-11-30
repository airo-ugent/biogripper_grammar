---
id: blk_spine_covered_gill_raker_one_way_rake
name: Spine-covered gill raker one-way rake
organism: 'Teleosts: Hoplias malabaricus, Serrasalmus maculatus (piscivores), Parapimelodus
  spp., Hypostomus commersonii, Clarias gariepinus'
structure: Each raker is clothed along its length in a field of small pointed spines
  (roughly 5-103 per raker in the six species measured), and the rakers themselves
  cant out of the arch at an acute angle. The arch and raker epithelium additionally
  bears protuberances whose summits carry taste buds, and mucus cells opening between
  them.
function: In predators the spined rakers seize prey, stop it escaping back out of
  the pharyngeal cavity and help swallow it; in filterers they keep adjacent rakers
  from closing, add capture surface and move the retained mat toward the oesophagus.
  The protuberances lift the taste buds above the surface so particles are sampled
  before being accepted.
mechanism: The spine field behaves as a forest of short cantilevered hooks with anisotropic
  friction - easy to pass one way, catching the other - so flow and contact drive
  trapped matter along the raker in one direction and oppose regurgitation. Spine
  length and spacing stay sub-millimetre and only weakly related to fish length while
  raker length grows, so the hook texture is a fixed surface scale on a screen that
  changes size. Secreted mucus lubricates the bolus past the hooks rather than gluing
  particles down.
bio_scale_mm:
- 1.4
- 36.5
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: spines_per_raker
  min: 5.4
  max: 103.2
  unit: count
  note: Almeida 2013 Table 2 column n; the table header says per gill arch and the
    text says per raker - ambiguous, use as a density proxy
- name: spine_length
  min: 0.02
  max: 1.23
  unit: mm
  note: reported regression intercepts; several cells look misaligned in the extracted
    text (negative values), so read as order of magnitude only
- name: spine_spacing
  min: 0.03
  max: 0.73
  unit: mm
  note: same table and same caveat; spine spacing showed no relationship with fish
    length
- name: spine_over_raker_length
  min: 0.005
  max: 0.2
  unit: '-'
  note: 'derived from the two reported ranges: the hook field stays fine while the
    raker grows'
- name: printed_spine_height
  min: 1.5
  max: 5.0
  unit: mm
  note: 'proposed FDM floor for a durable hook: about 2 mm in TPU 95A at 0.4 mm nozzle,
    1.5 mm in PETG/PLA'
- name: printed_spine_pitch
  min: 1.5
  max: 4.0
  unit: mm
  note: 'proposed: keep the spine solid fraction low enough that debris passes between
    hooks instead of bridging them'
- name: protuberance_sensor_window
  min: null
  max: null
  unit: '-'
  note: taste buds sit at the summit of epithelial protuberances so they project above
    the surface (Elsheikh 2013); a printed analogue is a raised window for a sensor
    taxel, dimension not reported
references:
- doi: 10.1590/s0103-84782013005000142
  arxiv: null
  title: 'Gill rakers in six teleost species: influence of feeding habit and body
    size'
  year: 2013
  resolved: true
- doi: 10.1016/j.jobaz.2013.07.005
  arxiv: null
  title: Scanning electronic microscopic studies of gill arches and rakers in relation
    to feeding habits of some fresh water fishes
  year: 2013
  resolved: true
- doi: 10.1242/jeb.000703
  arxiv: null
  title: Mucus function and crossflow filtration in a fish with gill rakers removed
    versus intact
  year: 2007
  resolved: true
tags:
- capture
- scrape
- brush
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'Directly overlaps blk_snake_scale / pad_scales (anisotropic friction) - it
  is kept because it adds a second, independently evolved one-way hook texture with
  a parameter set (hook length, pitch, count per supporting element) that the snake-scale
  card does not carry, and because Almeida''s stated function is scraping plus preventing
  regurgitation, i.e. transport against backflow, which is what a debris pad needs
  in a wipe stroke. The anisotropy itself is my inference from spine orientation and
  the stated anti-regurgitation role; no friction measurement is reported, so a drawdown
  coupon test is needed before promotion. Scale warning: biological spines are 0.02-1.2
  mm and unreproducible in FDM, so the brick copies the principle (raked hooks on
  a supporting comb), not the size. The third reference''s title was copied from the
  search result; I read its abstract.'
provenance:
  query: gill rakers filter feeding particle capture
  seed: s097
  source: openalex
  worker: s097
  batch: 1
---

# Spine-covered gill raker one-way rake

Organism: Teleosts: Hoplias malabaricus, Serrasalmus maculatus (piscivores), Parapimelodus spp., Hypostomus commersonii, Clarias gariepinus.

Structure. Each raker is clothed along its length in a field of small pointed spines (roughly 5-103 per raker in the six species measured), and the rakers themselves cant out of the arch at an acute angle. The arch and raker epithelium additionally bears protuberances whose summits carry taste buds, and mucus cells opening between them.

Function. In predators the spined rakers seize prey, stop it escaping back out of the pharyngeal cavity and help swallow it; in filterers they keep adjacent rakers from closing, add capture surface and move the retained mat toward the oesophagus. The protuberances lift the taste buds above the surface so particles are sampled before being accepted.

Mechanism. The spine field behaves as a forest of short cantilevered hooks with anisotropic friction - easy to pass one way, catching the other - so flow and contact drive trapped matter along the raker in one direction and oppose regurgitation. Spine length and spacing stay sub-millimetre and only weakly related to fish length while raker length grows, so the hook texture is a fixed surface scale on a screen that changes size. Secreted mucus lubricates the bolus past the hooks rather than gluing particles down.

Scale: organism 1.4 to 36.5 mm; proposed brick 25 to 60 mm.

References:
- Gill rakers in six teleost species: influence of feeding habit and body size (2013), doi:10.1590/s0103-84782013005000142
- Scanning electronic microscopic studies of gill arches and rakers in relation to feeding habits of some fresh water fishes (2013), doi:10.1016/j.jobaz.2013.07.005
- Mucus function and crossflow filtration in a fish with gill rakers removed versus intact (2007), doi:10.1242/jeb.000703

Notes. Directly overlaps blk_snake_scale / pad_scales (anisotropic friction) - it is kept because it adds a second, independently evolved one-way hook texture with a parameter set (hook length, pitch, count per supporting element) that the snake-scale card does not carry, and because Almeida's stated function is scraping plus preventing regurgitation, i.e. transport against backflow, which is what a debris pad needs in a wipe stroke. The anisotropy itself is my inference from spine orientation and the stated anti-regurgitation role; no friction measurement is reported, so a drawdown coupon test is needed before promotion. Scale warning: biological spines are 0.02-1.2 mm and unreproducible in FDM, so the brick copies the principle (raked hooks on a supporting comb), not the size. The third reference's title was copied from the search result; I read its abstract.
