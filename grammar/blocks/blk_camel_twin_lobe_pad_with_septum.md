---
id: blk_camel_twin_lobe_pad_with_septum
name: Camel twin-lobe pad with septum
organism: Camelus dromedarius (dromedary camel), contrasted with Vicugna pacos (Suri
  alpaca)
structure: 'The camelid foot is didactyl: each digit is wrapped in a broad oval fat
  pad, and in the camel the two pads are large and leathery and separated by an interdigital
  septum, with digits standing inside the cushion. In the alpaca the same plan is
  present but shrunken - one small pad per digit, joined only by an interdigital link
  near the proximal interphalangeal joint.'
function: The broad paired pads let a 400-600 kg camel walk at lower relative foot
  pressure than a 55-65 kg alpaca, and spread the load so no region under the foot
  is loaded far above its neighbours; they are also proposed to keep the foot from
  sinking into loose sand, though the authors note that habitat role is not separable
  from the pressure role.
mechanism: 'A compliant lobe flattens and bulges sideways under load, recruiting fresh
  contact area instead of raising pressure: camel contact area grew with velocity
  while alpaca contact area did not, at similar vertical ground reaction force scaling
  with body mass. Contact area scaled near-isometrically with mass in camels (M^0.90)
  against M^0.44 in alpacas, and the camel intercept was higher at any given mass,
  which is the geometry doing the work. The septum lets each lobe find its own height
  on uneven ground, and across seven regions under the foot the camel''s loading was
  more uniform than the alpaca''s, whose regional variation was greater.'
bio_scale_mm:
- 100.0
- 160.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: lobe count
  min: 2
  max: 4
  unit: count
  note: 2 is the biological didactyl case; more lobes is the obvious template extension
    for a palm pad
- name: inter-lobe groove width (printed)
  min: 1.5
  max: 6
  unit: mm
  note: printed analogue of the septum; must clear the 0.8 mm minimum wall
- name: groove depth as fraction of pad height
  min: 0.3
  max: 1.0
  unit: fraction
  note: printed proposal; a near-full-depth septum is what lets lobes move independently
- name: contact area scaling exponent
  min: 0.44
  max: 0.9
  unit: exponent on mass
  note: M^0.90 camel vs M^0.44 alpaca; the high exponent is the well-padded spreading
    case and is the number to measure on a coupon
- name: peak foot pressure
  min: 5
  max: 20
  unit: N/cm2 (~0.05-0.2 MPa)
  note: axis range of the camelid pressure plots over 0.44-2.47 m/s walking speeds;
    read off figure axes, not stated in the text
- name: pad length (printed)
  min: 15
  max: 40
  unit: mm
  note: tip family scale
- name: regional pressure uniformity
  min: null
  max: null
  unit: null
  note: score a printed pad on variance across sub-regions, not just mean pressure
    - that is the effect the camel demonstrates
references:
- doi: 10.1038/s41598-020-60795-9
  arxiv: null
  title: Biomechanical insights into the role of foot pads during locomotion in camelid
    species
  year: 2020
  resolved: true
- doi: 10.1371/journal.pone.0054784
  arxiv: null
  title: Size-Related Changes in Foot Impact Mechanics in Hoofed Mammals
  year: 2013
  resolved: true
tags:
- conform
- wrap
confidence: 0.8
status: verified
restricted: false
notes: 'Full text read but truncated at 20,000 characters, mid-sentence in the regional-pressure
  results, so no pad lengths are available: bio_scale_mm is derived from reported
  peak contact areas (order 1e2 to 4e2 cm2 on the figure axes) and the body masses,
  and should be treated as plus or minus 50%. The Warner 2013 reference is abstract-only
  and is cited for the supporting observation that impact force amplitude is held
  proportional to body size across 18-3157 kg of hoofed mammals, not as evidence for
  the septum. A third relevant hit, ''Regional plantar pressure distribution during
  walking in hoofed mammals'' (Panagiotopoulou 2011, on elephants and rhinos binding
  their toes in a flexible fibrous digital cushion), has no DOI or arXiv id in the
  hit record, so the schema would not let me cite it. Overlap: new tip geometry -
  no existing brick has a split or grooved pad; it reads as a pad_plain variant and
  it competes with seed s060 (conformable gripper pad). The groove is also a channel
  that keeps a cloth edge engaged over a convex pipe and an inside corner, which is
  why wrap is tagged.'
provenance:
  query: mammal foot pad structure cushioning
  seed: s053
  source: openalex
  worker: s053
  batch: 1
---

# Camel twin-lobe pad with septum

Organism: Camelus dromedarius (dromedary camel), contrasted with Vicugna pacos (Suri alpaca).

Structure. The camelid foot is didactyl: each digit is wrapped in a broad oval fat pad, and in the camel the two pads are large and leathery and separated by an interdigital septum, with digits standing inside the cushion. In the alpaca the same plan is present but shrunken - one small pad per digit, joined only by an interdigital link near the proximal interphalangeal joint.

Function. The broad paired pads let a 400-600 kg camel walk at lower relative foot pressure than a 55-65 kg alpaca, and spread the load so no region under the foot is loaded far above its neighbours; they are also proposed to keep the foot from sinking into loose sand, though the authors note that habitat role is not separable from the pressure role.

Mechanism. A compliant lobe flattens and bulges sideways under load, recruiting fresh contact area instead of raising pressure: camel contact area grew with velocity while alpaca contact area did not, at similar vertical ground reaction force scaling with body mass. Contact area scaled near-isometrically with mass in camels (M^0.90) against M^0.44 in alpacas, and the camel intercept was higher at any given mass, which is the geometry doing the work. The septum lets each lobe find its own height on uneven ground, and across seven regions under the foot the camel's loading was more uniform than the alpaca's, whose regional variation was greater.

Scale: organism 100 to 160 mm; proposed brick 15 to 40 mm.

References:
- Biomechanical insights into the role of foot pads during locomotion in camelid species (2020), doi:10.1038/s41598-020-60795-9
- Size-Related Changes in Foot Impact Mechanics in Hoofed Mammals (2013), doi:10.1371/journal.pone.0054784

Notes. Full text read but truncated at 20,000 characters, mid-sentence in the regional-pressure results, so no pad lengths are available: bio_scale_mm is derived from reported peak contact areas (order 1e2 to 4e2 cm2 on the figure axes) and the body masses, and should be treated as plus or minus 50%. The Warner 2013 reference is abstract-only and is cited for the supporting observation that impact force amplitude is held proportional to body size across 18-3157 kg of hoofed mammals, not as evidence for the septum. A third relevant hit, 'Regional plantar pressure distribution during walking in hoofed mammals' (Panagiotopoulou 2011, on elephants and rhinos binding their toes in a flexible fibrous digital cushion), has no DOI or arXiv id in the hit record, so the schema would not let me cite it. Overlap: new tip geometry - no existing brick has a split or grooved pad; it reads as a pad_plain variant and it competes with seed s060 (conformable gripper pad). The groove is also a channel that keeps a cloth edge engaged over a convex pipe and an inside corner, which is why wrap is tagged.
