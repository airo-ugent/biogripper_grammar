---
id: blk_bee_louse_comb_toothed_claw
name: Bee louse comb-toothed claw
organism: 'Braula coeca (bee louse, Diptera: Braulidae) on Apis mellifera'
structure: The pretarsal claws are strongly broadened and split across their width
  into a row of comb-like teeth whose dimensions match the diameter of the host bee's
  body hairs, and the tarsal chain carries lateral stoppers that block over-flexion.
function: It keeps a wingless fly anchored in a densely setose, constantly moving
  coat; detachment from the host is fatal for this parasite. Attachment forces average
  a safety factor of about 1130 (force per body weight).
mechanism: Several hairs enter one interstice at a time, and as they slip they run
  into the narrowing gap between spines, so pull-out load becomes wedging and friction
  spread over many teeth instead of one contact point. The lateral stoppers keep the
  tarsus from folding so far that the comb loses its bite, which is what lets the
  same element hold hard and stay stable during fast host movement. Release is by
  torsion of the tarsal chain, swinging the comb out of the hair bundle rather than
  pulling it straight out.
bio_scale_mm:
- 0.05
- 0.35
print_scale_mm:
- 12.0
- 35.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
parameters:
- name: teeth per claw comb
  min: 6
  max: 20
  unit: count
  note: source says a high number of comb-like teeth; range is my proposal for a 12-35
    mm brick
- name: tooth pitch
  min: 0.4
  max: 1.5
  unit: mm
  note: printed; must exceed the diameter of the fibre to be captured (hairy media,
    looped pile)
- name: interstice width at mouth
  min: 0.5
  max: 2.0
  unit: mm
  note: printed; the gap that admits several fibres at once
- name: interstice narrowing taper
  min: 5
  max: 25
  unit: deg
  note: my formalisation of hairs slipping toward a narrow gap between spines
- name: claw breadth enlargement
  min: 2
  max: 5
  unit: x single-hook width
  note: 'source: strongly broadened claws; breadth is what buys multiple fibres per
    contact'
- name: tooth depth
  min: 1.0
  max: 3.5
  unit: mm
  note: printed; deeper teeth capture more fibres but resist torsion release
- name: tooth tip radius
  min: 0.15
  max: 0.45
  unit: mm
  note: printed; smallest reliable TPU/PETG feature at a 0.4 mm nozzle
- name: torsion release angle
  min: 20
  max: 90
  unit: deg
  note: printed; the biological quick-detach is tarsal-chain torsion
references:
- doi: 10.1111/phen.12378
  arxiv: null
  title: The exceptional attachment ability of the ectoparasitic bee louse Braula
    coeca (Diptera, Braulidae) on the honeybee
  year: 2021
  resolved: true
- doi: 10.1038/s41598-025-32804-2
  arxiv: null
  title: 'Functional morphology of the leg musculature in the marine seal louse: adaptations
    for high-performance attachment to diving hosts'
  year: 2025
  resolved: true
tags:
- grasp
- lock
- brush
- capture
- conform
confidence: 0.68
status: verified
restricted: false
notes: 'Only the abstract of Buscher 2021 was available to me (no text_file in the
  hits), plus the one-paragraph account in Preuss 2025, which states that Braula coeca
  and the louse fly Crataerina pallida reach safety factors of about 1000-3000 using
  comb-like structures and tridentate claws to interlock with host hairs or feather
  barbs. Overlaps: blk_beetle_claw_spiny_interlocking_grip (Coleoptera, spiny claw)
  and pad_bristle; this card is different in that the comb is the claw itself, one
  element capturing many fibres, and it adds the torsion-release route. What is new
  for templates is the multi-fibre capture geometry: pitch and taper sized to the
  cleaning media. bio_scale_mm [0.05, 0.35] is my estimate for the tarsus/claw unit
  of a small fly; no dimension is reported in the abstract I read. No FDM or other
  print of this mechanism in these sources.'
provenance:
  query: ectoparasite claw attachment host hair
  seed: o016
  source: openalex
  worker: o016
  batch: 2
---

# Bee louse comb-toothed claw

Organism: Braula coeca (bee louse, Diptera: Braulidae) on Apis mellifera.

Structure. The pretarsal claws are strongly broadened and split across their width into a row of comb-like teeth whose dimensions match the diameter of the host bee's body hairs, and the tarsal chain carries lateral stoppers that block over-flexion.

Function. It keeps a wingless fly anchored in a densely setose, constantly moving coat; detachment from the host is fatal for this parasite. Attachment forces average a safety factor of about 1130 (force per body weight).

Mechanism. Several hairs enter one interstice at a time, and as they slip they run into the narrowing gap between spines, so pull-out load becomes wedging and friction spread over many teeth instead of one contact point. The lateral stoppers keep the tarsus from folding so far that the comb loses its bite, which is what lets the same element hold hard and stay stable during fast host movement. Release is by torsion of the tarsal chain, swinging the comb out of the hair bundle rather than pulling it straight out.

Scale: organism 0.05 to 0.35 mm; proposed brick 12 to 35 mm.

References:
- The exceptional attachment ability of the ectoparasitic bee louse Braula coeca (Diptera, Braulidae) on the honeybee (2021), doi:10.1111/phen.12378
- Functional morphology of the leg musculature in the marine seal louse: adaptations for high-performance attachment to diving hosts (2025), doi:10.1038/s41598-025-32804-2

Notes. Only the abstract of Buscher 2021 was available to me (no text_file in the hits), plus the one-paragraph account in Preuss 2025, which states that Braula coeca and the louse fly Crataerina pallida reach safety factors of about 1000-3000 using comb-like structures and tridentate claws to interlock with host hairs or feather barbs. Overlaps: blk_beetle_claw_spiny_interlocking_grip (Coleoptera, spiny claw) and pad_bristle; this card is different in that the comb is the claw itself, one element capturing many fibres, and it adds the torsion-release route. What is new for templates is the multi-fibre capture geometry: pitch and taper sized to the cleaning media. bio_scale_mm [0.05, 0.35] is my estimate for the tarsus/claw unit of a small fly; no dimension is reported in the abstract I read. No FDM or other print of this mechanism in these sources.
