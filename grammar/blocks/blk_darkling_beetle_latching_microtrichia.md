---
id: blk_darkling_beetle_latching_microtrichia
name: Darkling beetle latching microtrichia with secretion film
organism: Tribolium castaneum and Zophobas rugipes (Tenebrionidae, darkling beetles);
  thoracic dorso-medial field (TDM) and the mating inner elytral surface
structure: Beetles that fly lock elytron to thorax/abdomen with macroscopic catch
  devices backed by fields of microtrichia on the inner elytral surface and the adjacent
  pterothorax. Under the TDM the epidermal cells carry large electron-lucent vesicles
  joined to rough endoplasmic reticulum, and both the microtrichia and the underlying
  cuticle are perforated by dense pore channels; air-dried beetles keep a non-volatile
  film on the intact surface that ethanol/acetone dehydration strips away.
function: 'It finishes the elytra-to-body arresting mechanism: the closed cover stays
  put under flight and abrasion loads but must also let go so the elytra can swing
  open and be folded again thousands of times without chafing the mating surfaces.'
mechanism: A dense micro-asperity field multiplied real contact area, and the secreted
  film bridging it adds a thin viscous layer, so the joint is stiff in compression
  and normal pull-off yet shears away easily. The film makes the coupling compliant
  instead of hard, giving soft engagement and soft release and damping the impact
  at the end of closure.
bio_scale_mm:
- 1.0
- 5.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Dental-wax casts taken from the TDM of living beetles to show the surface film (replication
  in a mould, not a print), Gorb 1999
actuation:
- passive
- host_jaw
parameters:
- name: microtrichia height
  min: null
  max: null
  unit: um
  note: not measured in the abstract; micron scale and far below FDM feature resolution
- name: printed asperity pitch
  min: 0.4
  max: 1.2
  unit: mm
  note: proposed only, no source value; set by what a 0.4 mm nozzle can repeat on
    a latch face
- name: interfacial film thickness
  min: null
  max: null
  unit: um
  note: source proves presence of a non-volatile film, not its thickness; printed
    analogue is a greased or TPU interleaf
- name: rows of elastic latching setae
  min: 2
  max: 2
  unit: count
  note: 'comparative case Coccinella septempunctata: two setal rows on the internal
    elytral edges store elastic energy (Yuan 2022)'
- name: latch release time
  min: 3
  max: null
  unit: ms
  note: Coccinella elytra open within 3 ms in the initial phase at 66.49 +/- 21.29
    rad/s (Yuan 2022) - a target for a printed releasable latch
- name: elastic-energy share of opening power
  min: 40
  max: 40
  unit: '%'
  note: stored elastic potential in the compressed setae supplies about 40% of deployment
    power (Yuan 2022)
references:
- doi: 10.1002/(sici)1097-4687(199905)240:2<101::aid-jmor2>3.0.co;2-7
  arxiv: null
  title: 'Ultrastructure of the thoracic dorso-medial field (TDM) in the elytra-to-body
    arresting mechanism in Tenebrionid Beetles (Coleoptera: Tenebrionidae)'
  year: 1999
  resolved: true
- doi: 10.3762/bjnano.9.75
  arxiv: null
  title: 'Effect of microtrichia on the interlocking mechanism in the Asian ladybeetle,
    Harmonia axyridis (Coleoptera: Coccinellidae)'
  year: 2018
  resolved: true
- doi: 10.1242/jeb.244343
  arxiv: null
  title: 'Inside the coupling of ladybird beetle elytra: elastic setae can facilitate
    swift deployment'
  year: 2022
  resolved: true
tags:
- lock
- adhere
confidence: 0.35
status: verified
restricted: false
notes: 'Overlaps blk_elytral_microtrichia_directional (bricks.json:1754, Harmonia
  axyridis, dry directional friction) and partly blk_elytral_setae_spring_latch (bricks.json:1766).
  New content: a different family and body part (tenebrionid thoracic TDM) and the
  chemical half of the story - a secreted non-volatile film that supplies releasable
  tack and soft coupling/release, which the pure dry-friction brick lacks. Read abstract
  only (no text_file for this hit), so no dimensional data; bio_scale_mm is my estimate
  for a tenebrionid elytron/thorax field, not a source value, and print_scale_mm is
  proposed. Genuine FDM reproduction of microtrichia is out of reach; the printable
  version is a coarse asperity latch with a soft TPU or greased interleaf. Because
  there is no FDM evidence, this card would not qualify for the adhesion-without-vacuum
  class - filed under insect mechanisms only.'
provenance:
  query: beetle elytra locking mechanism
  seed: b004
  source: openalex
  worker: b004
  batch: 3
---

# Darkling beetle latching microtrichia with secretion film

Organism: Tribolium castaneum and Zophobas rugipes (Tenebrionidae, darkling beetles); thoracic dorso-medial field (TDM) and the mating inner elytral surface.

Structure. Beetles that fly lock elytron to thorax/abdomen with macroscopic catch devices backed by fields of microtrichia on the inner elytral surface and the adjacent pterothorax. Under the TDM the epidermal cells carry large electron-lucent vesicles joined to rough endoplasmic reticulum, and both the microtrichia and the underlying cuticle are perforated by dense pore channels; air-dried beetles keep a non-volatile film on the intact surface that ethanol/acetone dehydration strips away.

Function. It finishes the elytra-to-body arresting mechanism: the closed cover stays put under flight and abrasion loads but must also let go so the elytra can swing open and be folded again thousands of times without chafing the mating surfaces.

Mechanism. A dense micro-asperity field multiplied real contact area, and the secreted film bridging it adds a thin viscous layer, so the joint is stiff in compression and normal pull-off yet shears away easily. The film makes the coupling compliant instead of hard, giving soft engagement and soft release and damping the impact at the end of closure.

Scale: organism 1 to 5 mm; proposed brick 15 to 40 mm.

Other print evidence (not FDM):
- Dental-wax casts taken from the TDM of living beetles to show the surface film (replication in a mould, not a print), Gorb 1999

References:
- Ultrastructure of the thoracic dorso-medial field (TDM) in the elytra-to-body arresting mechanism in Tenebrionid Beetles (Coleoptera: Tenebrionidae) (1999), doi:10.1002/(sici)1097-4687(199905)240:2<101::aid-jmor2>3.0.co;2-7
- Effect of microtrichia on the interlocking mechanism in the Asian ladybeetle, Harmonia axyridis (Coleoptera: Coccinellidae) (2018), doi:10.3762/bjnano.9.75
- Inside the coupling of ladybird beetle elytra: elastic setae can facilitate swift deployment (2022), doi:10.1242/jeb.244343

Notes. Overlaps blk_elytral_microtrichia_directional (bricks.json:1754, Harmonia axyridis, dry directional friction) and partly blk_elytral_setae_spring_latch (bricks.json:1766). New content: a different family and body part (tenebrionid thoracic TDM) and the chemical half of the story - a secreted non-volatile film that supplies releasable tack and soft coupling/release, which the pure dry-friction brick lacks. Read abstract only (no text_file for this hit), so no dimensional data; bio_scale_mm is my estimate for a tenebrionid elytron/thorax field, not a source value, and print_scale_mm is proposed. Genuine FDM reproduction of microtrichia is out of reach; the printable version is a coarse asperity latch with a soft TPU or greased interleaf. Because there is no FDM evidence, this card would not qualify for the adhesion-without-vacuum class - filed under insect mechanisms only.
