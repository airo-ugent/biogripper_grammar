---
id: blk_radular_band_renewed_by_trailing_end
name: Radular band renewed by trailing-end secretion
organism: Pulmonata (air-breathing snails and slugs; Runham 1963 works on the radulae
  of two pulmonate species, not named in the abstract)
structure: 'The radula is a thin chitinous tooth band lying on a living epithelial
  carpet, with a permanent secretory zone of odontoblasts at its rear end and a subradular
  membrane gluing band to carpet along the way. The carpet is two-faced: an upper
  epithelium that travels with the band, and a lower epithelium attached to the band
  by that membrane and pulled on where the supralateral radular tensor muscles insert.'
function: 'It gives the animal a rasping surface that never has to be sharpened: the
  band is carried forward out of the contact zone while its leading teeth wear, and
  new band material is added at the back at the same rate. One organ therefore holds
  unhardened, hardening and fully used teeth at the same time, already arranged in
  the order in which they get used.'
mechanism: Secretion at the trailing end pushes the whole band anteriorly at a steady
  rate, and the upper epithelium moves forward with it, releases the material that
  hardens (tans) the band and then dies, so hardness grows along the travel path.
  The lower carpet is produced near the odontoblasts but starts out moving anteriorly
  at only about a quarter of the band's rate, flattens from a columnar to a pavement
  epithelium, and is then taken to move at the band's rate, so the young band rides
  over a backing that first lags and then catches up by spreading thin. At the extreme
  front the carpet turns columnar again and secretes a cuticle continuous with the
  buccal cuticle, which lifts band and membrane off the carpet; freed, both change
  staining in a way the source reads as reversal of the tanning, and they break up.
bio_scale_mm:
- 2.0
- 10.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
- other
parameters:
- name: carrier_to_band_speed_ratio
  min: 0.25
  max: 1.0
  unit: ratio
  note: 'the one number in the source: the lower carpet moves at a quarter of the
    radula rate near the secretory zone and matches it further forward (Runham 1963);
    below 1 is what makes a printed skin advance relative to its backing'
- name: skin_advance_per_stroke_mm
  min: 0.5
  max: 4.0
  unit: mm
  note: proposed; fresh surface presented per wipe or brush stroke
- name: skin_thickness_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: proposed; 0.4 mm is one pass of a standard nozzle, and a TPU 95A film in this
    band stays flexible over a 90 mm span
- name: hardened_zone_fraction_of_band
  min: 0.3
  max: 0.8
  unit: fraction
  note: biology tans the band progressively along its travel; printed single-material
    as higher wall count or infill in the working strip and a soft tail behind it
- name: tooth_or_bristle_row_pitch_mm
  min: 1.5
  max: 4.0
  unit: mm
  note: proposed; no row spacing is given in this seed
- name: carrier_band_stored_length_mm
  min: 100.0
  max: 400.0
  unit: mm
  note: proposed service length; 200 advances at 2 mm
- name: supply_roll_core_diameter_mm
  min: 10.0
  max: 30.0
  unit: mm
  note: proposed; keep above the set-free bend limit of a 0.4 to 1.2 mm TPU skin,
    and sized to fit inside the finger body
- name: band_working_width_mm
  min: 12.0
  max: 30.0
  unit: mm
  note: proposed fingertip face width, matching the existing pad family
references:
- doi: 10.1242/jcs.s3-104.66.271
  arxiv: null
  title: A study of the replacement mechanism of the pulmonate radula
  year: 1963
  resolved: true
tags:
- wipe
- conform
- clean
- scrape
confidence: 0.45
status: parked
restricted: false
notes: 'OVERLAP: nearest existing brick is blk_advancing_radular_tooth_row_ribbon
  (verified; limpet, a chain of identical rasp segments re-indexed by hand). The increment
  here is that the band is continuous and is fed by trailing-end secretion over a
  backing that initially lags at a quarter of its rate, which maps to a spool-fed
  skin with a supply roll and a take-up, not to a segment cartridge; that is also
  what makes a fresh wiping face appear every stroke rather than every manual re-index.
  Secondary overlap with blk_chiton_radula_conveyor_belt_tooth_rows on the soft-behind
  / hard-ahead gradient (its ''soft backing zone length'' parameter is the same idea),
  and with blk_gastropod_rasping_ribbon_on_chitin and blk_radular_one_way_cloth_feed_slot
  on the ribbon-as-media-conveyor reading. Relevance: brief-02 gap 8 asks exactly
  for a zoology reference for the radula, and this is a real replacement-mechanism
  study rather than an analogy; but gap 9 of the batch-1 decision file keeps hard
  printed scraping elements out of the task set, so the card should be read as a self-renewing
  compliant wiping surface, and the scrape tag is the curator''s call. WEAKNESS: criterion
  4 is met, criterion 1 is not - nothing in this seed was printed by anybody, so printability
  rests on the plain mechanical argument that a 0.4 to 1.2 mm TPU 95A skin at 12 to
  30 mm width prints as a loop and runs over a 10 to 30 mm core, and the biology is
  a secretory organ that no print can imitate literally (the secretion step becomes
  a wound roll). bio_scale_mm is my order-of-magnitude estimate for a whole pulmonate
  ribbon, not a source measurement, following the disclosure convention accepted on
  blk_gastropod_rasping_ribbon_on_chitin; print_scale_mm is my proposal, chosen as
  a fingertip-length carrier so a stored skin roll fits inside the finger body, consistent
  with sibling radula cards at 20 to 60, 25 to 55 and 50 to 110 mm. The abstract gives
  sequence and rates only - no spacing, thickness or modulus - so the measured morphometry
  gap 8 wants is not closable from this seed; unread title-only leads that probably
  carry it are 10.1038/194992b0 (rate of radula replacement, likely the number this
  card lacks), 10.1093/mollus/eyab007 (radula packing and storage by tooth morphology),
  10.9710/kjm.2015.31.1.49 (SEM tooth structure of bithyniids) and 10.1093/oxfordjournals.mollus.a065518
  (Patella vulgata radula tooth hardness) - I saw only their titles, so none is cited
  above and none should be. Actuation list is a design mapping, not a source claim:
  the 1963 paper is histology and says nothing about robots; ''other'' is manual skin
  change, ''servo'' is the feed roll, ''passive'' is drag by the wiping stroke. No
  printed text was fetched for this seed and no embedded instructions were encountered.'
provenance:
  query: radula tooth replacement ribbon
  seed: z013
  source: crossref
  worker: z013
  batch: 2
---

# Radular band renewed by trailing-end secretion

Organism: Pulmonata (air-breathing snails and slugs; Runham 1963 works on the radulae of two pulmonate species, not named in the abstract).

Structure. The radula is a thin chitinous tooth band lying on a living epithelial carpet, with a permanent secretory zone of odontoblasts at its rear end and a subradular membrane gluing band to carpet along the way. The carpet is two-faced: an upper epithelium that travels with the band, and a lower epithelium attached to the band by that membrane and pulled on where the supralateral radular tensor muscles insert.

Function. It gives the animal a rasping surface that never has to be sharpened: the band is carried forward out of the contact zone while its leading teeth wear, and new band material is added at the back at the same rate. One organ therefore holds unhardened, hardening and fully used teeth at the same time, already arranged in the order in which they get used.

Mechanism. Secretion at the trailing end pushes the whole band anteriorly at a steady rate, and the upper epithelium moves forward with it, releases the material that hardens (tans) the band and then dies, so hardness grows along the travel path. The lower carpet is produced near the odontoblasts but starts out moving anteriorly at only about a quarter of the band's rate, flattens from a columnar to a pavement epithelium, and is then taken to move at the band's rate, so the young band rides over a backing that first lags and then catches up by spreading thin. At the extreme front the carpet turns columnar again and secretes a cuticle continuous with the buccal cuticle, which lifts band and membrane off the carpet; freed, both change staining in a way the source reads as reversal of the tanning, and they break up.

Scale: organism 2 to 10 mm; proposed brick 45 to 90 mm.

References:
- A study of the replacement mechanism of the pulmonate radula (1963), doi:10.1242/jcs.s3-104.66.271

Notes. OVERLAP: nearest existing brick is blk_advancing_radular_tooth_row_ribbon (verified; limpet, a chain of identical rasp segments re-indexed by hand). The increment here is that the band is continuous and is fed by trailing-end secretion over a backing that initially lags at a quarter of its rate, which maps to a spool-fed skin with a supply roll and a take-up, not to a segment cartridge; that is also what makes a fresh wiping face appear every stroke rather than every manual re-index. Secondary overlap with blk_chiton_radula_conveyor_belt_tooth_rows on the soft-behind / hard-ahead gradient (its 'soft backing zone length' parameter is the same idea), and with blk_gastropod_rasping_ribbon_on_chitin and blk_radular_one_way_cloth_feed_slot on the ribbon-as-media-conveyor reading. Relevance: brief-02 gap 8 asks exactly for a zoology reference for the radula, and this is a real replacement-mechanism study rather than an analogy; but gap 9 of the batch-1 decision file keeps hard printed scraping elements out of the task set, so the card should be read as a self-renewing compliant wiping surface, and the scrape tag is the curator's call. WEAKNESS: criterion 4 is met, criterion 1 is not - nothing in this seed was printed by anybody, so printability rests on the plain mechanical argument that a 0.4 to 1.2 mm TPU 95A skin at 12 to 30 mm width prints as a loop and runs over a 10 to 30 mm core, and the biology is a secretory organ that no print can imitate literally (the secretion step becomes a wound roll). bio_scale_mm is my order-of-magnitude estimate for a whole pulmonate ribbon, not a source measurement, following the disclosure convention accepted on blk_gastropod_rasping_ribbon_on_chitin; print_scale_mm is my proposal, chosen as a fingertip-length carrier so a stored skin roll fits inside the finger body, consistent with sibling radula cards at 20 to 60, 25 to 55 and 50 to 110 mm. The abstract gives sequence and rates only - no spacing, thickness or modulus - so the measured morphometry gap 8 wants is not closable from this seed; unread title-only leads that probably carry it are 10.1038/194992b0 (rate of radula replacement, likely the number this card lacks), 10.1093/mollus/eyab007 (radula packing and storage by tooth morphology), 10.9710/kjm.2015.31.1.49 (SEM tooth structure of bithyniids) and 10.1093/oxfordjournals.mollus.a065518 (Patella vulgata radula tooth hardness) - I saw only their titles, so none is cited above and none should be. Actuation list is a design mapping, not a source claim: the 1963 paper is histology and says nothing about robots; 'other' is manual skin change, 'servo' is the feed roll, 'passive' is drag by the wiping stroke. No printed text was fetched for this seed and no embedded instructions were encountered.
