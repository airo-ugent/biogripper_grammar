---
id: blk_antennal_cleaner_pass_through_comb
name: Antennal cleaner pass-through comb
organism: Hymenoptera foreleg cleaner (ants, bees) and the cockroach glossa scraper
  (Periplaneta americana, Blattella germanica)
structure: A comb and a captive gap on the foreleg that the antenna is drawn through,
  used in combination with the mouthparts. In the German cockroach the flagellum is
  instead pulled over the tongue, and the swept debris is manipulated toward the hypopharynx.
function: It keeps the antennal flagellum clear of dust, spores and adsorbed hydrocarbons,
  which the review ties to maintaining high temporal resolution of odour signals.
  In social insects this pass-through routine is a main way conidia are stripped off
  a filiform appendage.
mechanism: 'The cleaned member is gripped on both sides of a fixed comb, so every
  millimetre of pull is a wipe and the contact load is set by the gap rather than
  by muscle force the animal could lose. Debris is either deposited on the substrate
  or collected in a channel and swallowed at the end of the bout, so the comb is not
  the only capture stage. Duration is judged from the far end: marginal sensilla on
  antennal segments 20-24 read the bending of the flagellomeres, telling the insect
  when the whole length has passed through.'
bio_scale_mm:
- 0.5
- 3.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: notch gap width
  min: 0.8
  max: 3.0
  unit: mm
  note: no source value; set by what is stripped - a tendon cable (route brick), a
    finger segment or a 3 mm instrument shaft
- name: interference at gap
  min: 0.2
  max: 0.8
  unit: mm
  note: proposed; the radial squeeze that makes pull-through wipe
- name: comb tooth pitch
  min: 1.0
  max: 2.5
  unit: mm
  note: proposed; FDM floor
- name: tooth tip radius
  min: 0.3
  max: 0.8
  unit: mm
  note: proposed; sharp enough to enter a debris bed, round enough not to cut
- name: wrap angle of captive gap
  min: 180
  max: 300
  unit: deg
  note: proposed; the biological cleaner closes almost right around the antenna
- name: debris conveyance groove depth
  min: 0.8
  max: 2.0
  unit: mm
  note: from the observation that swept debris is moved along into a collection point
- name: pull-through stroke length
  min: 20
  max: 60
  unit: mm
  note: one full pass of the cleaned member
references:
- doi: 10.3390/insects4040609
  arxiv: null
  title: Grooming Behavior as a Mechanism of Insect Disease Defense
  year: 2013
  resolved: true
tags:
- brush
- scrape
- clean
- capture
- conform
confidence: 0.68
status: verified
restricted: false
notes: 'Overlap: pad_bristle (template) and seeds s081-s083 / s092 (antenna cleaner,
  tarsal comb, mosquito antenna comb), which cover the same organ from the array side;
  this card''s contribution is the captive pass-through geometry plus the debris-conveyance
  groove, and the stop-cue idea (judge a clean by the bend at the far end of what
  you pulled through, which pairs with pad_pocket''s Hall taxels). Honest limit: the
  review only says the hymenopteran foreleg ''possesses a structure designed as an
  antennal cleaner'' used with the mouthparts - no morphology, no dimensions, and
  the primary-literature vocabulary (strigil, galea, pecten) is absent from the text
  I read, so structure and numbers are deliberately coarse and partly proposed. 0.5-3.0
  mm is my estimate for a cleaner/glossa on a bee or cockroach foreleg. Printed as
  one TPU part (a finger segment with a compliant O-notch) or TPU body with a PETG
  comb insert; no source printed it.'
provenance:
  query: dust removal insect cuticle grooming efficiency
  seed: s112
  source: openalex
  worker: s112
  batch: 1
---

# Antennal cleaner pass-through comb

Organism: Hymenoptera foreleg cleaner (ants, bees) and the cockroach glossa scraper (Periplaneta americana, Blattella germanica).

Structure. A comb and a captive gap on the foreleg that the antenna is drawn through, used in combination with the mouthparts. In the German cockroach the flagellum is instead pulled over the tongue, and the swept debris is manipulated toward the hypopharynx.

Function. It keeps the antennal flagellum clear of dust, spores and adsorbed hydrocarbons, which the review ties to maintaining high temporal resolution of odour signals. In social insects this pass-through routine is a main way conidia are stripped off a filiform appendage.

Mechanism. The cleaned member is gripped on both sides of a fixed comb, so every millimetre of pull is a wipe and the contact load is set by the gap rather than by muscle force the animal could lose. Debris is either deposited on the substrate or collected in a channel and swallowed at the end of the bout, so the comb is not the only capture stage. Duration is judged from the far end: marginal sensilla on antennal segments 20-24 read the bending of the flagellomeres, telling the insect when the whole length has passed through.

Scale: organism 0.5 to 3 mm; proposed brick 25 to 60 mm.

References:
- Grooming Behavior as a Mechanism of Insect Disease Defense (2013), doi:10.3390/insects4040609

Notes. Overlap: pad_bristle (template) and seeds s081-s083 / s092 (antenna cleaner, tarsal comb, mosquito antenna comb), which cover the same organ from the array side; this card's contribution is the captive pass-through geometry plus the debris-conveyance groove, and the stop-cue idea (judge a clean by the bend at the far end of what you pulled through, which pairs with pad_pocket's Hall taxels). Honest limit: the review only says the hymenopteran foreleg 'possesses a structure designed as an antennal cleaner' used with the mouthparts - no morphology, no dimensions, and the primary-literature vocabulary (strigil, galea, pecten) is absent from the text I read, so structure and numbers are deliberately coarse and partly proposed. 0.5-3.0 mm is my estimate for a cleaner/glossa on a bee or cockroach foreleg. Printed as one TPU part (a finger segment with a compliant O-notch) or TPU body with a PETG comb insert; no source printed it.
