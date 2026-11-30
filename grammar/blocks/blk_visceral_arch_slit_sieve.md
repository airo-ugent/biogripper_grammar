---
id: blk_visceral_arch_slit_sieve
name: Visceral-arch slit sieve
organism: Gadus morhua (Atlantic cod) larvae, 7-24 days post-hatch
structure: A row of visceral arches in the pharynx of a larval fish, spaced closely
  enough that the gaps between neighbouring arches form slots across the water the
  animal drinks. Water leaves mouth-first between the arches and particles are stranded
  in those slots.
function: It retains algal cells above a size threshold from the ingested stream,
  so the larva concentrates food at rates far above plain drinking. It is the size-selective
  element of the feeding apparatus, and its retention band shifts as the larvae grow.
mechanism: 'Flow is driven through the array and the slot width, not stickiness, decides
  what stops: a particle wider than the inter-arch gap bridges two arches and is held
  while water passes. Retention therefore climbs steeply once particle size approaches
  the gap, which is why 14 um cells passed at drinking rate while 6-10 um cells were
  concentrated hundreds-fold and the >8 um fraction in the gut fell from 39.2% to
  12.6% between day 7 and day 12.'
bio_scale_mm:
- 0.5
- 3.0
print_scale_mm:
- 12.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: slot_gap_mm
  min: 0.4
  max: 3.0
  unit: mm
  note: printed gap between adjacent ribs; the bio cut-off is ~0.008 mm, so a print
    in this band catches fibres, crumbs and debris rather than single cells
- name: retained_particle_um
  min: 6.0
  max: 20.0
  unit: um
  note: particle band the larvae actually concentrated per the source abstract (6-10
    um Dunaliella, 20 um dinoflagellate); the bio reference band, not a print target
- name: rib_pitch_mm
  min: 1.5
  max: 6.0
  unit: mm
  note: centre-to-centre spacing of the arch ribs; proposed, the source gives no arch
    spacing
- name: rib_height_mm
  min: 3.0
  max: 12.0
  unit: mm
  note: protrusion of a rib above the pad face; proposed
- name: rib_count
  min: 3
  max: 9
  unit: count
  note: number of arches across the sweeping width; proposed
- name: rib_taper_deg
  min: 0.0
  max: 15.0
  unit: deg
  note: wedge on each rib so the slot mouth is wider than its floor and debris jams
    on the entry lips; geometry proposed, the source does not report taper
- name: sweep_width_mm
  min: 12.0
  max: 45.0
  unit: mm
  note: brick width matching a fingertip pad that sweeps a tile face
- name: base_skin_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: continuous backing under the ribs so captured debris stays on the tool side
    and is shed on release; proposed
references:
- doi: 10.1111/j.1095-8649.1991.tb04358.x
  arxiv: null
  title: 'Algae as first food for cod larvae, Gadus morhua L.: filter feeding or ingestion
    by accident?'
  year: 1991
  resolved: true
tags:
- capture
- brush
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'The only hit in seed s079 whose abstract carries real mechanism content. It
  is a debris-capture organ rather than a surface scraper, but the batch brief lists
  gill rakers and branchial filters under ''scraping and wiping organs'', so the card
  is filed under this seed. CAVEAT: bio_scale_mm is NOT reported by the source - the
  abstract gives only particle sizes in um and larval age in days, so 0.5-3 mm is
  my inference for the arch array of a 24-day post-hatch cod larva and should be treated
  as a placeholder until a full text is fetched. print_scale_mm is chosen from the
  gripper side, not from any printed precedent: a 12-45 mm tip comb is what fits a
  cobot fingertip pad. No source printed this. Mechanical argument for promotion criterion
  1: an array of 3-9 cantilevered ribs at 0.4-3 mm slot pitch prints as one TPU part
  on a 0.4 mm nozzle with no support material inside the slot. Overlap: nothing promoted
  in batch 0 is a filter comb; the closest registry entry is pad_bristle (insect grooming
  combs and setae, still no source card), and if that seed returns a comb card this
  should merge with it as a slot-geometry variant. Off-class risk: the curator may
  prefer to refile this under debris capture.'
provenance:
  query: fish teeth scraping algae feeding mechanics
  seed: s079
  source: crossref
  worker: s079
  batch: 1
---

# Visceral-arch slit sieve

Organism: Gadus morhua (Atlantic cod) larvae, 7-24 days post-hatch.

Structure. A row of visceral arches in the pharynx of a larval fish, spaced closely enough that the gaps between neighbouring arches form slots across the water the animal drinks. Water leaves mouth-first between the arches and particles are stranded in those slots.

Function. It retains algal cells above a size threshold from the ingested stream, so the larva concentrates food at rates far above plain drinking. It is the size-selective element of the feeding apparatus, and its retention band shifts as the larvae grow.

Mechanism. Flow is driven through the array and the slot width, not stickiness, decides what stops: a particle wider than the inter-arch gap bridges two arches and is held while water passes. Retention therefore climbs steeply once particle size approaches the gap, which is why 14 um cells passed at drinking rate while 6-10 um cells were concentrated hundreds-fold and the >8 um fraction in the gut fell from 39.2% to 12.6% between day 7 and day 12.

Scale: organism 0.5 to 3 mm; proposed brick 12 to 45 mm.

References:
- Algae as first food for cod larvae, Gadus morhua L.: filter feeding or ingestion by accident? (1991), doi:10.1111/j.1095-8649.1991.tb04358.x

Notes. The only hit in seed s079 whose abstract carries real mechanism content. It is a debris-capture organ rather than a surface scraper, but the batch brief lists gill rakers and branchial filters under 'scraping and wiping organs', so the card is filed under this seed. CAVEAT: bio_scale_mm is NOT reported by the source - the abstract gives only particle sizes in um and larval age in days, so 0.5-3 mm is my inference for the arch array of a 24-day post-hatch cod larva and should be treated as a placeholder until a full text is fetched. print_scale_mm is chosen from the gripper side, not from any printed precedent: a 12-45 mm tip comb is what fits a cobot fingertip pad. No source printed this. Mechanical argument for promotion criterion 1: an array of 3-9 cantilevered ribs at 0.4-3 mm slot pitch prints as one TPU part on a 0.4 mm nozzle with no support material inside the slot. Overlap: nothing promoted in batch 0 is a filter comb; the closest registry entry is pad_bristle (insect grooming combs and setae, still no source card), and if that seed returns a comb card this should merge with it as a slot-geometry variant. Off-class risk: the curator may prefer to refile this under debris capture.
