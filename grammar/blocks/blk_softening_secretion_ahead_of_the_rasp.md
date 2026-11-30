---
id: blk_softening_secretion_ahead_of_the_rasp
name: Softening secretion ahead of the rasp
organism: Urosalpinx cinerea and Eupleura caudata etterae (muricid drill snails)
structure: A protrusible proboscis carrying the radula on its odontophore cartilages,
  together with an accessory boring organ in the proboscis wall that presses on the
  worked surface and secretes onto it. After the proboscis is amputated the radula
  and cartilages regrow from a blastema-like cell cap at the stump, much as a vertebrate
  limb regenerates.
function: It excavates a hole through another mollusc's calcified shell and rasps
  the loosened material away. Boring only resumed once the regenerated radula and
  associated structures were functional, 11 to 34 days after amputation, which makes
  the boring capability, not the ribbon, the design target.
mechanism: 'The secretion rather than the tool fixes the excavated geometry: snails
  with minute, still-misshapen regenerating radulae bored holes that matched those
  of normal adults in form and size. The rasp therefore only has to confine the site
  and clear softened material, which decouples the accuracy of the cut from the accuracy
  and wear state of the teeth. The ribbon is a consumable in any case - earliest regrown
  teeth were already worn by abrasion - so the tip is designed to be replaced, not
  to last.'
bio_scale_mm:
- 1.0
- 20.0
print_scale_mm:
- 20.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: rasp band width
  min: 15
  max: 40
  unit: mm
  note: Printed suggestion for a fingertip; the 1972 abstract gives no dimension.
- name: tooth pitch
  min: 1.5
  max: 6
  unit: mm
  note: Printed suggestion; no biological value reported.
- name: standoff of the delivery lip ahead of the tooth line
  min: 1
  max: 5
  unit: mm
  note: Printed knob for placing the softening media in front of the cut; the ABO
    presses against the surface ahead of the radula in the source description.
- name: first boring after apparatus loss
  min: 11
  max: 34
  unit: days
  note: Carriker 1972; read as a consumable service window for a replaceable rasp
    cassette.
- name: radula present in the regenerate
  min: 8
  max: 12
  unit: days
  note: Carriker 1972; blastema by day 4.
- name: rows worked before replacement
  min: 10
  max: 100
  unit: count
  note: My printed-template knob; continuous renewal is reported (Vortsepneva 2022)
    with no count.
references:
- doi: 10.2307/1540056
  arxiv: null
  title: REGENERATION OF THE PROBOSCIS OF MURICID GASTROPODS AFTER AMPUTATION, WITH
    EMPHASIS ON THE RADULA AND CARTILAGES
  year: 1972
  resolved: true
- doi: 10.1002/jmor.21538
  arxiv: null
  title: Main patterns of radula formation and ontogeny in Gastropoda
  year: 2022
  resolved: true
tags:
- scrape
- clean
- wipe
- capture
confidence: 0.5
status: parked
restricted: false
notes: 'Abstract only (oa_url present but no text_file). Overlap: blk_snail_jaw_and_radula_rasp_pair
  and blk_protrusible_radula_over_its_support own the rasp-on-its-support idea, blk_mucus-channel_fluid_reservoir_pad
  owns delivering fluid through a printed channel, and blk_advancing_radular_tooth_row_ribbon
  owns continuous renewal; blk_fingerprint_ridge_moisture-softened_skin owns softening
  at the contact. The new content is the experimental decoupling result - borehole
  form and size are set by the chemistry, not by the teeth - which argues for a printed
  tip whose softening-media lip, not its tooth geometry, defines the cut, plus a replaceable
  rasp cassette justified by the regeneration timings. bio_scale_mm [1, 20] is my
  assumption: the abstract reports no size at all, so treat it as unverified. print_scale_mm
  chosen as a fingertip tip with room for a reservoir behind the tooth line; the chemistry
  itself is not reproduced by FDM, which is why confidence sits at 0.5. Actuation
  ''other'' is the fluid/softening delivery.'
provenance:
  query: radula functional morphology feeding gastropod
  seed: z009
  source: openalex
  worker: z009
  batch: 2
---

# Softening secretion ahead of the rasp

Organism: Urosalpinx cinerea and Eupleura caudata etterae (muricid drill snails).

Structure. A protrusible proboscis carrying the radula on its odontophore cartilages, together with an accessory boring organ in the proboscis wall that presses on the worked surface and secretes onto it. After the proboscis is amputated the radula and cartilages regrow from a blastema-like cell cap at the stump, much as a vertebrate limb regenerates.

Function. It excavates a hole through another mollusc's calcified shell and rasps the loosened material away. Boring only resumed once the regenerated radula and associated structures were functional, 11 to 34 days after amputation, which makes the boring capability, not the ribbon, the design target.

Mechanism. The secretion rather than the tool fixes the excavated geometry: snails with minute, still-misshapen regenerating radulae bored holes that matched those of normal adults in form and size. The rasp therefore only has to confine the site and clear softened material, which decouples the accuracy of the cut from the accuracy and wear state of the teeth. The ribbon is a consumable in any case - earliest regrown teeth were already worn by abrasion - so the tip is designed to be replaced, not to last.

Scale: organism 1 to 20 mm; proposed brick 20 to 50 mm.

References:
- REGENERATION OF THE PROBOSCIS OF MURICID GASTROPODS AFTER AMPUTATION, WITH EMPHASIS ON THE RADULA AND CARTILAGES (1972), doi:10.2307/1540056
- Main patterns of radula formation and ontogeny in Gastropoda (2022), doi:10.1002/jmor.21538

Notes. Abstract only (oa_url present but no text_file). Overlap: blk_snail_jaw_and_radula_rasp_pair and blk_protrusible_radula_over_its_support own the rasp-on-its-support idea, blk_mucus-channel_fluid_reservoir_pad owns delivering fluid through a printed channel, and blk_advancing_radular_tooth_row_ribbon owns continuous renewal; blk_fingerprint_ridge_moisture-softened_skin owns softening at the contact. The new content is the experimental decoupling result - borehole form and size are set by the chemistry, not by the teeth - which argues for a printed tip whose softening-media lip, not its tooth geometry, defines the cut, plus a replaceable rasp cassette justified by the regeneration timings. bio_scale_mm [1, 20] is my assumption: the abstract reports no size at all, so treat it as unverified. print_scale_mm chosen as a fingertip tip with room for a reservoir behind the tooth line; the chemistry itself is not reproduced by FDM, which is why confidence sits at 0.5. Actuation 'other' is the fluid/softening delivery.
