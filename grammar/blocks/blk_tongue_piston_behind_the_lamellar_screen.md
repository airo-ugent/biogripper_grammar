---
id: blk_tongue_piston_behind_the_lamellar_screen
name: Tongue piston behind the lamellar screen
organism: Anas platyrhynchos (mallard and dabbling ducks)
structure: 'The tongue is a long narrow hydrostat (mean total length 63 mm: apex 8
  mm, body with prominence 49 mm, root 6 mm; 5-17 mm wide) bound to the floor of the
  bill by a frenulum and stiffened internally by the entoglossal cartilage, with a
  fat cushion under its mucosa. Its flanks carry raised serrated ridges - the paired
  lingual combs with jagged edges, which turn up rostrally and merge with the raised
  rostral edge of the triangular lingual prominence.'
function: 'It is the pump and the seal of the filter apparatus: the duck draws water
  in at the front of the closed bill, drives it out through the lamellar comb, and
  keeps the food behind. The same organ also conveys items over or under its dorsal
  surface toward the oesophagus, so one element both pressurises the flow and moves
  solids.'
mechanism: 'The body presses against the palate so the chamber between tongue and
  bill closes, and its raised combs and prominence edges act as flanges that stop
  flow leaking back around the sides; the expelled water then has to cross the lamellar
  screen. Because the piston is soft-skinned over a fat cushion and backed by cartilage,
  it conforms to whatever sits between it and the palate, so trapped items are squeezed
  rather than jamming the stroke. The screen is cleaned by the same stroke that loads
  it: detritus leaves with the outflow instead of accumulating in the gaps.'
bio_scale_mm:
- 16.0
- 63.0
print_scale_mm:
- 50.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- host_jaw
- passive
parameters:
- name: piston element total length
  min: 63
  max: 63
  unit: mm
  note: domestic duck tongue mean length (6.3 cm)
- name: piston body length
  min: 49
  max: 49
  unit: mm
  note: body plus lingual prominence
- name: piston body width
  min: 16
  max: 17
  unit: mm
  note: apex 1.6 cm, body 1.7 cm; root narrows to 5 mm
- name: sealing flange height
  min: null
  max: null
  unit: mm
  note: lingual combs and the rostral prominence edge are described as raised above
    the body, but the fetched text gives no height
- name: piston stroke
  min: null
  max: null
  unit: mm
  note: not reported; sources describe suction and expulsion without excursion or
    pressure
- name: screen pitch paired with piston
  min: 0.8
  max: 1.5
  unit: mm
  note: mallard lamellar pitch (6.8-12.4 lamellae/cm) that this piston works against
- name: printed pad length
  min: 50
  max: 90
  unit: mm
  note: 'proposed: one full finger so the pad and its flanges seal along the whole
    stroke'
- name: printed backing thickness
  min: 3
  max: 8
  unit: mm
  note: proposed stiff light backbone (PLA or 100% infill) under a TPU skin, as the
    entoglossum does under the fat
references:
- doi: 10.1371/journal.pone.0115143
  arxiv: null
  title: 'Wild Mallards Have More ''Goose-Like'' Bills Than Their Ancestors: A Case
    of Anthropogenic Influence?'
  year: 2014
  resolved: true
- doi: 10.1007/s00435-016-0302-2
  arxiv: null
  title: 'Morphofunctional study of the tongue in the domestic duck (Anas platyrhynchos
    f. domestica, Anatidae): LM and SEM study'
  year: 2016
  resolved: true
tags:
- clean
- conform
- brush
- capture
confidence: 0.5
status: parked
restricted: false
notes: 'Overlap: closest to blk_pumping_lateral_grooved_bat_tongue, blk_tongue_hydrostat_imprint_pad,
  blk_tendon_compressed_tongue_hydrostat_column and blk_duck_tongue_median_groove_debris_channel;
  the screen side is blk_duck_bill_lamellae_sieve_comb. Its distinct contribution
  is the pairing rule: a conforming sealed piston plus a fixed screen, so the sieve
  is flushed by the working stroke - which is what a wet wiping gripper needs to keep
  a brushing edge from packing. Numbers are honest morphology only; neither source
  measured flow, pressure or excursion, so the two null parameters above are flagged
  as gaps and confidence is lower because the brick is only useful as a pad-and-screen
  pair, not alone. Kurk 2008 (The bill of evolution, Leiden thesis) reads directly
  on this transport mechanism and on the filter-versus-graze incompatibility, but
  the hit carries no DOI and no arXiv id, so it cannot be listed as a reference under
  the schema; its abstract and the fetched oa_url page (which turned out to be the
  repository record, not full text) are the extent of what I have from it. No printed
  version in any source.'
provenance:
  query: duck bill lamellae filter feeding morphology
  seed: z006
  source: openalex
  worker: z006
  batch: 2
---

# Tongue piston behind the lamellar screen

Organism: Anas platyrhynchos (mallard and dabbling ducks).

Structure. The tongue is a long narrow hydrostat (mean total length 63 mm: apex 8 mm, body with prominence 49 mm, root 6 mm; 5-17 mm wide) bound to the floor of the bill by a frenulum and stiffened internally by the entoglossal cartilage, with a fat cushion under its mucosa. Its flanks carry raised serrated ridges - the paired lingual combs with jagged edges, which turn up rostrally and merge with the raised rostral edge of the triangular lingual prominence.

Function. It is the pump and the seal of the filter apparatus: the duck draws water in at the front of the closed bill, drives it out through the lamellar comb, and keeps the food behind. The same organ also conveys items over or under its dorsal surface toward the oesophagus, so one element both pressurises the flow and moves solids.

Mechanism. The body presses against the palate so the chamber between tongue and bill closes, and its raised combs and prominence edges act as flanges that stop flow leaking back around the sides; the expelled water then has to cross the lamellar screen. Because the piston is soft-skinned over a fat cushion and backed by cartilage, it conforms to whatever sits between it and the palate, so trapped items are squeezed rather than jamming the stroke. The screen is cleaned by the same stroke that loads it: detritus leaves with the outflow instead of accumulating in the gaps.

Scale: organism 16 to 63 mm; proposed brick 50 to 90 mm.

References:
- Wild Mallards Have More 'Goose-Like' Bills Than Their Ancestors: A Case of Anthropogenic Influence? (2014), doi:10.1371/journal.pone.0115143
- Morphofunctional study of the tongue in the domestic duck (Anas platyrhynchos f. domestica, Anatidae): LM and SEM study (2016), doi:10.1007/s00435-016-0302-2

Notes. Overlap: closest to blk_pumping_lateral_grooved_bat_tongue, blk_tongue_hydrostat_imprint_pad, blk_tendon_compressed_tongue_hydrostat_column and blk_duck_tongue_median_groove_debris_channel; the screen side is blk_duck_bill_lamellae_sieve_comb. Its distinct contribution is the pairing rule: a conforming sealed piston plus a fixed screen, so the sieve is flushed by the working stroke - which is what a wet wiping gripper needs to keep a brushing edge from packing. Numbers are honest morphology only; neither source measured flow, pressure or excursion, so the two null parameters above are flagged as gaps and confidence is lower because the brick is only useful as a pad-and-screen pair, not alone. Kurk 2008 (The bill of evolution, Leiden thesis) reads directly on this transport mechanism and on the filter-versus-graze incompatibility, but the hit carries no DOI and no arXiv id, so it cannot be listed as a reference under the schema; its abstract and the fetched oa_url page (which turned out to be the repository record, not full text) are the extent of what I have from it. No printed version in any source.
