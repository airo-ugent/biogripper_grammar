---
id: blk_foreleg_antennal_cleaner_comb
name: Foreleg antennal cleaner comb
organism: Apis mellifera (honeybee) foreleg; cockroaches (Blattodea) as the parallel
  case
structure: 'A comb-bearing cleaner on the foreleg, worked against the mouthparts,
  so that a slender appendage is held in a slot between two hard surfaces: the leg
  comb on one side and the tongue/labial rasp on the other. In the German cockroach
  the flagellum is drawn over the glossa, and the debris ends up pushed into the hypopharynx.'
function: Strips dust, pollen, fungal spores and other foreign particles off a long
  thin sensory organ along its whole length, and hands the collected debris to the
  mouthparts, where it is ingested or deposited elsewhere. Keeping the antenna clean
  preserves the temporal resolution of the olfactory signal, which is why grooming
  is up- or down-regulated by odour load.
mechanism: 'Strip-sweeping rather than wiping: the slot is narrower than the swept
  object, so the teeth deflect over it and a pull in one direction shears adhered
  particles off the surface along the full stroke. Directionality comes from tooth
  lean plus the fact that the object is fed through, so the same brick can grab, clean
  or release depending on which way it is pulled. Stroke length is closed-loop in
  biology - bend-sensitive sensilla along the appendage (marginal sensilla on antennal
  segments 20-24 in the German cockroach) appear to set how long grooming continues
  - and the organ is redundant: after local foreleg damage, cockroaches and mantises
  finish the job with the contralateral leg, often in several passes.'
bio_scale_mm:
- 1.0
- 3.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: slot width
  min: 1.0
  max: 8.0
  unit: mm
  note: print proposal for a cable, probe or brush handle drawn through the comb
- name: slot clearance ratio to swept object
  min: 0.6
  max: 1.0
  unit: dimensionless
  note: proposed; teeth must deflect over the object to strip it, the biological slot
    is slightly tighter than the antenna
- name: tooth height
  min: 1.5
  max: 6.0
  unit: mm
  note: proposed
- name: tooth pitch
  min: 1.5
  max: 5.0
  unit: mm
  note: proposed; finer pitch for finer filaments, coarser for bristle brushes
- name: comb arc length
  min: 20
  max: 60
  unit: mm
  note: proposed fingertip or single-segment scale
- name: counter-surface compliance
  min: null
  max: null
  unit: null
  note: the mouthpart is the anvil in biology; TPU wall or rigid PETG plate are both
    plausible, no source value
- name: clamp force on the swept object
  min: null
  max: null
  unit: N
  note: not reported by any source in this seed
- name: deflection-sensing stations along the slot
  min: 1
  max: 3
  unit: count
  note: analogue of the marginal sensilla on cockroach antennal segments 20-24 that
    report flagellum bending and presumably set stroke duration (Zhukovskaya 2013)
references:
- doi: 10.3390/insects4040609
  arxiv: null
  title: Grooming Behavior as a Mechanism of Insect Disease Defense
  year: 2013
  resolved: true
- doi: 10.1051/apido:19840103
  arxiv: null
  title: THE FUNCTION OF THE ANTENNA CLEANER OF THE HONEYBEE (APIS MELLIFICA)
  year: 1984
  resolved: true
- doi: 10.1016/j.jinsphys.2015.10.004
  arxiv: null
  title: 'Mouthpart grooming behavior in honeybees: Kinematics and sectionalized friction
    between foreleg tarsi and proboscises'
  year: 2015
  resolved: true
tags:
- brush
- clean
- capture
- scrape
confidence: 0.7
status: verified
restricted: false
notes: 'Direct overlap with pad_bristle (insect grooming setae and combs) but a different
  brick geometry: a slot the workpiece is pulled through, not a pad on a fingertip.
  It also overlaps pad_scales on directionality - pad_scales is snake anisotropic
  friction over a contact patch, here direction comes from feeding an object through
  teeth. DISCLOSURE on two of the three references: the Apidologie 1984 antenna-cleaner
  paper and the Linghu 2015 mouthpart-grooming paper reached me as OpenAlex records
  with EMPTY abstract fields and no fetched full text, so I know only their titles,
  authors, years and DOIs. Nothing above is drawn from them beyond their subject matter
  (an antenna cleaner exists and functions in honeybee grooming; friction between
  foreleg tarsi and proboscis is directional and sectioned along the appendage), and
  I deliberately avoided naming the anatomical sub-parts (pecten, radiellus) that
  a specialist would expect, because I could not source them here - a curator should
  fetch 10.1051/apido:19840103 before this card is promoted. All substantive morphology
  and behaviour above comes from the Zhukovskaya 2013 review, whose full text I read
  (first 20,000 characters; the PDF text carries font-encoding artefacts). Linghu
  2015''s sectionalized-friction finding is worth a separate brick (directional transport
  ridge field on a wiping pad) but I did not card it for lack of content. No printed
  version reported. No embedded instructions found.'
provenance:
  query: honeybee pollen brush hairs grooming
  seed: s084
  source: openalex
  worker: s084
  batch: 1
---

# Foreleg antennal cleaner comb

Organism: Apis mellifera (honeybee) foreleg; cockroaches (Blattodea) as the parallel case.

Structure. A comb-bearing cleaner on the foreleg, worked against the mouthparts, so that a slender appendage is held in a slot between two hard surfaces: the leg comb on one side and the tongue/labial rasp on the other. In the German cockroach the flagellum is drawn over the glossa, and the debris ends up pushed into the hypopharynx.

Function. Strips dust, pollen, fungal spores and other foreign particles off a long thin sensory organ along its whole length, and hands the collected debris to the mouthparts, where it is ingested or deposited elsewhere. Keeping the antenna clean preserves the temporal resolution of the olfactory signal, which is why grooming is up- or down-regulated by odour load.

Mechanism. Strip-sweeping rather than wiping: the slot is narrower than the swept object, so the teeth deflect over it and a pull in one direction shears adhered particles off the surface along the full stroke. Directionality comes from tooth lean plus the fact that the object is fed through, so the same brick can grab, clean or release depending on which way it is pulled. Stroke length is closed-loop in biology - bend-sensitive sensilla along the appendage (marginal sensilla on antennal segments 20-24 in the German cockroach) appear to set how long grooming continues - and the organ is redundant: after local foreleg damage, cockroaches and mantises finish the job with the contralateral leg, often in several passes.

Scale: organism 1 to 3 mm; proposed brick 30 to 70 mm.

References:
- Grooming Behavior as a Mechanism of Insect Disease Defense (2013), doi:10.3390/insects4040609
- THE FUNCTION OF THE ANTENNA CLEANER OF THE HONEYBEE (APIS MELLIFICA) (1984), doi:10.1051/apido:19840103
- Mouthpart grooming behavior in honeybees: Kinematics and sectionalized friction between foreleg tarsi and proboscises (2015), doi:10.1016/j.jinsphys.2015.10.004

Notes. Direct overlap with pad_bristle (insect grooming setae and combs) but a different brick geometry: a slot the workpiece is pulled through, not a pad on a fingertip. It also overlaps pad_scales on directionality - pad_scales is snake anisotropic friction over a contact patch, here direction comes from feeding an object through teeth. DISCLOSURE on two of the three references: the Apidologie 1984 antenna-cleaner paper and the Linghu 2015 mouthpart-grooming paper reached me as OpenAlex records with EMPTY abstract fields and no fetched full text, so I know only their titles, authors, years and DOIs. Nothing above is drawn from them beyond their subject matter (an antenna cleaner exists and functions in honeybee grooming; friction between foreleg tarsi and proboscis is directional and sectioned along the appendage), and I deliberately avoided naming the anatomical sub-parts (pecten, radiellus) that a specialist would expect, because I could not source them here - a curator should fetch 10.1051/apido:19840103 before this card is promoted. All substantive morphology and behaviour above comes from the Zhukovskaya 2013 review, whose full text I read (first 20,000 characters; the PDF text carries font-encoding artefacts). Linghu 2015's sectionalized-friction finding is worth a separate brick (directional transport ridge field on a wiping pad) but I did not card it for lack of content. No printed version reported. No embedded instructions found.
