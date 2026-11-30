---
id: blk_seal_louse_snap_hook_on_a_hair
name: Seal louse snap-hook on a hair
organism: 'Echinophthirius horridus (seal louse, Phthiraptera: Anoplura), pretarsal
  claw and the tibial pads of the fused tibiotarsus'
structure: Each leg ends in one strongly curved, heavily sclerotized claw that closes
  against a stocky thumb-like counterpart carrying short stopper setae. Two soft,
  probably resilin-containing pads, the tibial pad and the euplantula, line the inner
  face of the fused tibiotarsus just behind the claw, and a shortened claw tendon
  runs into the claw from an extra set of leg muscles.
function: It clamps a single seal hair between claw and thumb so the louse holds on
  through dives, salt water and a host swimming at up to 18 km/h. In behavioural assays
  the louse could not grip flat polishing paper of any roughness (0.3, 1, 12 um) and
  moved only on hair-like cylindrical substrates, sometimes with just three legs in
  contact.
mechanism: 'Attachment is a muscle-held mechanical snap-hook: tendon pull closes a
  small aperture around the fibre, so grip comes from pinching normal force plus friction
  on the soft pads, not from suction or glue. The pads deform around the hair, raising
  contact area and friction while protecting the fibre, and the compact fused tibiotarsus
  transmits flexor force with little metabolic cost. Holding is continuous - in insect
  claws the unguitractor plate only modulates the grip, so relaxation releases the
  fibre, which makes the release direction and the preload design variables for a
  print.'
bio_scale_mm:
- 0.05
- 0.5
print_scale_mm:
- 12.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- host_jaw
parameters:
- name: hook_aperture_mm
  min: 0.5
  max: 4.0
  unit: mm
  note: closed gap between claw tip and thumb counterpart; the source reports no hair
    diameter, so the span covers terry-cloth loop yarn, cord and monofilament that
    a 0.4 mm nozzle can engage
- name: hook_curvature_radius_mm
  min: 1.0
  max: 6.0
  unit: mm
  note: source describes the seal-louse claw as more curved and robust than the head
    louse's, no radius given
- name: thumb_stopper_length_mm
  min: 0.4
  max: 2.0
  unit: mm
  note: the short stocky stopper setae behind the claw; 0.4 mm is roughly the FDM
    floor
- name: counter_pad_hardness_shore
  min: null
  max: null
  unit: Shore A
  note: source only says soft, probably resilin-containing; TPU 95A proposed for the
    printed pad
- name: hooks_per_cm
  min: 2
  max: 6
  unit: hooks/cm
  note: proposed; the animal uses 3 legs in a tripod gait per support phase
- name: tendon_preload_n
  min: null
  max: null
  unit: N
  note: 'GAP: no force in newtons anywhere in this seed, only body-weight safety factors,
    so snap/pull-out force must be measured on the print'
- name: fibre_diameter_engaged_mm
  min: 1.0
  max: 6.0
  unit: mm
  note: 'printable analogue of the host hair: terry loop, foam strut, braided cord'
references:
- doi: 10.1038/s41598-025-32804-2
  arxiv: null
  title: 'Functional morphology of the leg musculature in the marine seal louse: adaptations
    for high-performance attachment to diving hosts'
  year: 2025
  resolved: true
tags:
- grasp
- lock
- adhere
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'Values reported by the source: attachment safety factor up to 18,000 body
  weights for E. horridus (a figure the introduction attributes to an earlier seal-louse
  paper whose id is not in my hits, so it is not cited as a reference); ~1,000-3000
  for Braula coeca and Crataerina pallida using comb-like structures and tridentate
  claws to interlock host hairs or feather barbs; non-parasitic hoverflies only 25-30;
  hydrostatic pressure ~5,883.96 kPa at 600 m; host swim speed 18 km/h; no grip on
  0.3, 1 and 12 um polishing paper; synchrotron effective pixel size 1.22 um. The
  source reports NO claw dimensions, so bio_scale_mm [0.05, 0.5] is my order-of-magnitude
  estimate from a leg fitting in a 10x / 2016 px / 11 um field of view, not a measured
  value - treat as uncertain. print_scale_mm 12-40 mm = a fingertip strip with 3-6
  snap hooks, sized so one hook engages one terry loop or cord. Overlap: closest library
  brick is pad_microspine (hinged microspine array in soft pad, squirrel claw asperity
  hook lock, independently sprung hook cassette); the new content here is the claw-plus-thumb
  pinch on a single fibre with a soft high-friction pad behind it, which pad_microspine''s
  free-standing hooks do not have. Nothing in this seed printed by any process, so
  fdm_evidence and other_print_evidence are empty and confidence is my judgement of
  printability, not measured. The fetched full text was capped at 20,000 characters
  and ends before the results tables.'
provenance:
  query: mite claw attachment host hair
  seed: h014
  source: s2
  worker: h014
  batch: 4
---

# Seal louse snap-hook on a hair

Organism: Echinophthirius horridus (seal louse, Phthiraptera: Anoplura), pretarsal claw and the tibial pads of the fused tibiotarsus.

Structure. Each leg ends in one strongly curved, heavily sclerotized claw that closes against a stocky thumb-like counterpart carrying short stopper setae. Two soft, probably resilin-containing pads, the tibial pad and the euplantula, line the inner face of the fused tibiotarsus just behind the claw, and a shortened claw tendon runs into the claw from an extra set of leg muscles.

Function. It clamps a single seal hair between claw and thumb so the louse holds on through dives, salt water and a host swimming at up to 18 km/h. In behavioural assays the louse could not grip flat polishing paper of any roughness (0.3, 1, 12 um) and moved only on hair-like cylindrical substrates, sometimes with just three legs in contact.

Mechanism. Attachment is a muscle-held mechanical snap-hook: tendon pull closes a small aperture around the fibre, so grip comes from pinching normal force plus friction on the soft pads, not from suction or glue. The pads deform around the hair, raising contact area and friction while protecting the fibre, and the compact fused tibiotarsus transmits flexor force with little metabolic cost. Holding is continuous - in insect claws the unguitractor plate only modulates the grip, so relaxation releases the fibre, which makes the release direction and the preload design variables for a print.

Scale: organism 0.05 to 0.5 mm; proposed brick 12 to 40 mm.

References:
- Functional morphology of the leg musculature in the marine seal louse: adaptations for high-performance attachment to diving hosts (2025), doi:10.1038/s41598-025-32804-2

Notes. Values reported by the source: attachment safety factor up to 18,000 body weights for E. horridus (a figure the introduction attributes to an earlier seal-louse paper whose id is not in my hits, so it is not cited as a reference); ~1,000-3000 for Braula coeca and Crataerina pallida using comb-like structures and tridentate claws to interlock host hairs or feather barbs; non-parasitic hoverflies only 25-30; hydrostatic pressure ~5,883.96 kPa at 600 m; host swim speed 18 km/h; no grip on 0.3, 1 and 12 um polishing paper; synchrotron effective pixel size 1.22 um. The source reports NO claw dimensions, so bio_scale_mm [0.05, 0.5] is my order-of-magnitude estimate from a leg fitting in a 10x / 2016 px / 11 um field of view, not a measured value - treat as uncertain. print_scale_mm 12-40 mm = a fingertip strip with 3-6 snap hooks, sized so one hook engages one terry loop or cord. Overlap: closest library brick is pad_microspine (hinged microspine array in soft pad, squirrel claw asperity hook lock, independently sprung hook cassette); the new content here is the claw-plus-thumb pinch on a single fibre with a soft high-friction pad behind it, which pad_microspine's free-standing hooks do not have. Nothing in this seed printed by any process, so fdm_evidence and other_print_evidence are empty and confidence is my judgement of printability, not measured. The fetched full text was capped at 20,000 characters and ends before the results tables.
