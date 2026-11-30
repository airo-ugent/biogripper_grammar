---
id: blk_twist_lever_flare_profile_along_the
name: Twist-lever flare profile along the chain
organism: 'Platyrrhini with a catarrhine control: Ateles geoffroyi and Alouatta (flare
  rising distally), Cebus albifrons (flat distally), Pithecia and Chiropotes (flare
  falling distally), Presbytis (constant throughout)'
structure: Proximal-end width of a caudal vertebra is the lateral development of its
  transverse process, the attachment site of M. caudalis lateralis and of slips of
  the flexor muscles. German plots that width relative to bone length along each tail
  and the genus differences are slopes along the chain, not just different levels.
function: The flare sets how much the animal can roll its tail at that point along
  it. Pithecia and Chiropotes keep rotation in the middle of the tail and lose it
  at the end, Ateles and Alouatta gain flare toward a tip that works as a fifth limb,
  Cebus holds the same shape through the middle of its tail, and Presbytis holds one
  shape over the whole tail.
mechanism: 'A wider process moves the tendon''s line of action farther from the vertebral
  axis, so the same cable tension yields more roll torque across that joint and more
  muscle attachment area at the same time. Grading the flare along the chain therefore
  places torsional freedom: a rising profile powers twist at the tip, a falling profile
  leaves a tip that can bend but not rotate, which is what a probing or wiping tip
  wants, and a flare that does not taper at the base is also what stops unintentional
  rotation while the animal hangs. Flare profile and waist profile are separate measured
  quantities in the source, so one template can put strength and twist in different
  places along the same chain.'
bio_scale_mm:
- 150.0
- 900.0
print_scale_mm:
- 40.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: flare_to_waist
  min: 1.0
  max: 2.2
  unit: ratio
  note: proximal-end width over midbone waist width at one link; German compares each
    station to length, never the two stations to each other, so this ratio is proposed
- name: tip_flare_to_base_flare
  min: 0.7
  max: 1.4
  unit: ratio
  note: 'the longitudinal slope of relative proximal width: falling about 0.7 to 0.9
    for the Pithecia and Chiropotes pattern, about 1.0 for Cebus and Presbytis, rising
    about 1.1 to 1.4 for the Ateles and Alouatta pattern; direction only from Fig.
    9, values proposed'
- name: roll_range_per_joint_deg
  min: 15
  max: 60
  unit: deg
  note: proposed; the biological claim is only greater rotational ability inferred
    from lever geometry
- name: twist_zone_start_fraction
  min: 0.2
  max: 0.5
  unit: ratio
  note: proposed; mirrors the transition fraction beyond which the distal discrimination
    appears
- name: link_length_mm
  min: 10
  max: 45
  unit: mm
  note: proposed
- name: wing_neck_thickness_mm
  min: 3
  max: 8
  unit: mm
  note: proposed floor so the flare survives tendon load in a 0.4 mm nozzle PETG or
    PLA part
- name: flare_angular_span_deg
  min: 0
  max: 120
  unit: deg
  note: proposed; how far the wing wraps from pure roll toward lateral bend
references:
- doi: 10.1002/ajpa.1330580414
  arxiv: null
  title: The Functional Morphology of Caudal Vertebrae in New World Monkeys
  year: 1982
  resolved: true
tags:
- grasp
- wrap
- reach
- stiffen
confidence: 0.62
status: parked
restricted: false
notes: 'OVERLAP: this is the longitudinal half of batch-01 h01 card blk_flared_vertebral_wings_for_axial_twist,
  which cards one winged link from the abstract; the genus-specific slopes along the
  tail (rising in Ateles and Alouatta, falling in Pithecia and Chiropotes, flat in
  Cebus and Presbytis) appear only in the Discussion and are the new content, so the
  curator may merge the two into one winged-segment family with the slope as a template
  field. Also overlaps blk_caudal_transverse_process_lever_tuning (Luger 2021, Organ
  2017, chameleon) and the `route` brick. The twist-locked distal tip is my design
  reading of the Pithecia pattern, not a claim German makes; her statement is only
  that rotation in the middle of the tail is perhaps lacking at the end. No millimetre
  or degree value in the source: bio_scale_mm [150, 900] is my estimate of tail span,
  print_scale_mm [40, 150] = a 4 to 6 link chain because a slope is only visible over
  several links. Empty evidence lists; nothing here was printed by anyone.'
provenance:
  query: The functional morphology of caudal vertebrae in New World monkeys
  seed: h01
  source: human
  worker: h01
  batch: 2
---

# Twist-lever flare profile along the chain

Organism: Platyrrhini with a catarrhine control: Ateles geoffroyi and Alouatta (flare rising distally), Cebus albifrons (flat distally), Pithecia and Chiropotes (flare falling distally), Presbytis (constant throughout).

Structure. Proximal-end width of a caudal vertebra is the lateral development of its transverse process, the attachment site of M. caudalis lateralis and of slips of the flexor muscles. German plots that width relative to bone length along each tail and the genus differences are slopes along the chain, not just different levels.

Function. The flare sets how much the animal can roll its tail at that point along it. Pithecia and Chiropotes keep rotation in the middle of the tail and lose it at the end, Ateles and Alouatta gain flare toward a tip that works as a fifth limb, Cebus holds the same shape through the middle of its tail, and Presbytis holds one shape over the whole tail.

Mechanism. A wider process moves the tendon's line of action farther from the vertebral axis, so the same cable tension yields more roll torque across that joint and more muscle attachment area at the same time. Grading the flare along the chain therefore places torsional freedom: a rising profile powers twist at the tip, a falling profile leaves a tip that can bend but not rotate, which is what a probing or wiping tip wants, and a flare that does not taper at the base is also what stops unintentional rotation while the animal hangs. Flare profile and waist profile are separate measured quantities in the source, so one template can put strength and twist in different places along the same chain.

Scale: organism 150 to 900 mm; proposed brick 40 to 150 mm.

References:
- The Functional Morphology of Caudal Vertebrae in New World Monkeys (1982), doi:10.1002/ajpa.1330580414

Notes. OVERLAP: this is the longitudinal half of batch-01 h01 card blk_flared_vertebral_wings_for_axial_twist, which cards one winged link from the abstract; the genus-specific slopes along the tail (rising in Ateles and Alouatta, falling in Pithecia and Chiropotes, flat in Cebus and Presbytis) appear only in the Discussion and are the new content, so the curator may merge the two into one winged-segment family with the slope as a template field. Also overlaps blk_caudal_transverse_process_lever_tuning (Luger 2021, Organ 2017, chameleon) and the `route` brick. The twist-locked distal tip is my design reading of the Pithecia pattern, not a claim German makes; her statement is only that rotation in the middle of the tail is perhaps lacking at the end. No millimetre or degree value in the source: bio_scale_mm [150, 900] is my estimate of tail span, print_scale_mm [40, 150] = a 4 to 6 link chain because a slope is only visible over several links. Empty evidence lists; nothing here was printed by anyone.
