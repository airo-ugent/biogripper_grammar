---
id: blk_shell_eyes_embedded_in_chiton_plates
name: Shell eyes embedded in chiton plates
organism: 'Polyplacophora (chitons): Schizochiton incisus and shell-eye-bearing genera
  of Chitonoidea'
structure: Some chiton genera carry true eyes - a lens and a retina - embedded inside
  the dorsal shell plates rather than on the head or on a stalk. Phylogenomic work
  on a Schizochiton incisus draft genome places the earliest origin of these organs
  in Schizochitonoidea, with further gains in other Chitonoidea genera, so the same
  trick of putting a sense organ inside hard armour evolved more than once.
function: It spreads light detection over the whole protected back surface, letting
  the animal monitor the substrate above it while keeping the sense organ flush with,
  and shielded by, the armour it is embedded in.
mechanism: 'The hard plate is penetrated by individually formed sensory units that
  are integral to the plate, with the soft tissue placed underneath rather than the
  organ sitting proud of the surface. Repeated independent origins in different superfamilies
  are a hint that a hard facing plate with through-thickness sensory inclusions is
  an easy, robust construction to evolve. As a brick: a rigid printed facing carrying
  an array of through-posts or bores with compliant backing, so contact is felt through
  a wear face.'
bio_scale_mm:
- 10.0
- 50.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: post or bore diameter
  min: 0.8
  max: 3
  unit: mm
  note: scaled far above the biological lens; single-filament-width printing and FDM
    feature floor
- name: post array pitch
  min: 3
  max: 12
  unit: mm
  note: design range, not source-reported
- name: facing plate thickness
  min: 1
  max: 4
  unit: mm
  note: the hard armour layer that the units pass through
- name: compliant backing thickness
  min: 1
  max: 5
  unit: mm
  note: analogue of the retina-side soft tissue under the plate
- name: post protrusion through the face
  min: 0.5
  max: 3
  unit: mm
  note: keep low so the hard face still wipes flat
- name: post taper in the bore
  min: 0
  max: 10
  unit: deg
  note: draft for a two-material print or for a press-fit post in a single print
references:
- doi: 10.1101/2022.12.12.520088
  arxiv: null
  title: Phylogenomic analyses shed light on the relationships of chiton superfamilies
    and shell-eye evolution
  year: 2022
  resolved: true
tags:
- conform
- grasp
- scrape
- clean
confidence: 0.35
status: verified
restricted: false
notes: 'Overlap: this is essentially the parked brick blk_sensory_pores_through_an_armour_plate
  (same organism group, same dorsal valve body part, bricks.json:7455), plus the pad_plain
  sensor ideas blk_sensor_carrying_cast_fingertip_skin_pad and blk_sensor_sandwich_pocket_in_printed
  and the tactile analogue blk_artificial_bristle_contact_whisker. Its value over
  that brick is the new reference: the 2022 abstract states the organs are true eyes
  with a lens AND retina embedded within the dorsal shells, that the earliest origin
  is in Schizochitonoidea with secondary gains in other Chitonoidea genera, i.e. the
  hard-plate-with-embedded-sensor construction was convergently evolved more than
  once - a design-robustness argument the parked brick may not carry. EVIDENCE LIMIT:
  the paper is phylogenomic; its only mechanical content is the sentence about lenses
  and retinas inside the shell. No sizes, no optics, no printing, and no force sensing
  at all - a printed chiton shell eye cannot be an eye, so the brick is only the geometric
  idea (hard units through a hard facing, soft beneath), which is why confidence is
  0.35 and fdm_evidence is empty. bio_scale_mm and all parameters are my estimates,
  not source values. Print scale chosen as a fingertip or scraper-face patch. No instruction
  of any kind appeared in the fetched data.'
provenance:
  query: chiton shell plates flexibility armour
  seed: b037
  source: crossref
  worker: b037
  batch: 3
---

# Shell eyes embedded in chiton plates

Organism: Polyplacophora (chitons): Schizochiton incisus and shell-eye-bearing genera of Chitonoidea.

Structure. Some chiton genera carry true eyes - a lens and a retina - embedded inside the dorsal shell plates rather than on the head or on a stalk. Phylogenomic work on a Schizochiton incisus draft genome places the earliest origin of these organs in Schizochitonoidea, with further gains in other Chitonoidea genera, so the same trick of putting a sense organ inside hard armour evolved more than once.

Function. It spreads light detection over the whole protected back surface, letting the animal monitor the substrate above it while keeping the sense organ flush with, and shielded by, the armour it is embedded in.

Mechanism. The hard plate is penetrated by individually formed sensory units that are integral to the plate, with the soft tissue placed underneath rather than the organ sitting proud of the surface. Repeated independent origins in different superfamilies are a hint that a hard facing plate with through-thickness sensory inclusions is an easy, robust construction to evolve. As a brick: a rigid printed facing carrying an array of through-posts or bores with compliant backing, so contact is felt through a wear face.

Scale: organism 10 to 50 mm; proposed brick 15 to 60 mm.

References:
- Phylogenomic analyses shed light on the relationships of chiton superfamilies and shell-eye evolution (2022), doi:10.1101/2022.12.12.520088

Notes. Overlap: this is essentially the parked brick blk_sensory_pores_through_an_armour_plate (same organism group, same dorsal valve body part, bricks.json:7455), plus the pad_plain sensor ideas blk_sensor_carrying_cast_fingertip_skin_pad and blk_sensor_sandwich_pocket_in_printed and the tactile analogue blk_artificial_bristle_contact_whisker. Its value over that brick is the new reference: the 2022 abstract states the organs are true eyes with a lens AND retina embedded within the dorsal shells, that the earliest origin is in Schizochitonoidea with secondary gains in other Chitonoidea genera, i.e. the hard-plate-with-embedded-sensor construction was convergently evolved more than once - a design-robustness argument the parked brick may not carry. EVIDENCE LIMIT: the paper is phylogenomic; its only mechanical content is the sentence about lenses and retinas inside the shell. No sizes, no optics, no printing, and no force sensing at all - a printed chiton shell eye cannot be an eye, so the brick is only the geometric idea (hard units through a hard facing, soft beneath), which is why confidence is 0.35 and fdm_evidence is empty. bio_scale_mm and all parameters are my estimates, not source values. Print scale chosen as a fingertip or scraper-face patch. No instruction of any kind appeared in the fetched data.
