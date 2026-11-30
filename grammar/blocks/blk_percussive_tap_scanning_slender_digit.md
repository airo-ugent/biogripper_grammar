---
id: blk_percussive_tap_scanning_slender_digit
name: Percussive tap-scanning slender digit
organism: Daubentonia madagascariensis (aye-aye)
structure: A single ultra-slender, elongated third digit with only two mobile links,
  swung from a very mobile digit root so its small tip strikes the substrate alone
  while the rest of the hand stays clear. Masurkar reproduced its envelope with a
  two-link arm model and a matching hardware mock-up.
function: The animal taps a branch or trunk repeatedly and listens between taps; a
  change in the reverberation tells it that a hollow gallery with larvae lies under
  the bark, so it only spends effort gouging where food actually is. Wang et al. describe
  the taps as how the aye-aye 'echolocates' for burrowing insects.
mechanism: 'The digit acts as a slender impactor: high slenderness concentrates the
  strike into a small contact patch, and its low mass lets the joint drive it at a
  steady rhythm with little reaction load on the hand. Hollow versus solid substrate
  returns different reverberation, which is read between taps. Masurkar treats the
  finger as an active acoustic actuator for tap-testing non-destructive evaluation
  and derives its Lagrangian two-link kinematics from tracked joint angles and tip
  trajectories, then replays them on a hardware model.'
bio_scale_mm:
- 70.0
- 120.0
print_scale_mm:
- 100.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
- other
parameters:
- name: digit slenderness (length / tip width)
  min: 12
  max: 30
  unit: '-'
  note: Proposed template; sources call the digit long and thin but give no ratio.
- name: number of mobile links in the probe
  min: 2
  max: 2
  unit: count
  note: Masurkar 2023 two-link kinematic model of the middle finger.
- name: tap stroke at the tip
  min: 5
  max: 25
  unit: mm
  note: Proposed template from the tracked trajectory envelope; no value in the abstract.
- name: tap rate
  min: 2
  max: 8
  unit: Hz
  note: Proposed. Sources say the rhythm and frequency of taps carry the information
    but never give a number.
- name: tip contact diameter
  min: 1
  max: 4
  unit: mm
  note: Proposed template; sets how finely the hollow/solid boundary can be resolved.
- name: probe working length
  min: 100
  max: 150
  unit: mm
  note: Chosen for a cobot reach finger, capped at the 150 mm print limit.
- name: link length ratio proximal/distal
  min: null
  max: null
  unit: '-'
  note: Masurkar fits link lengths to the tracked motion; the values are not in the
    abstract I could access.
references:
- doi: 10.1016/j.birob.2023.100134
  arxiv: null
  title: Aye-aye middle finger kinematic modeling and motion tracking during tap-scanning
  year: 2023
  resolved: true
- doi: 10.1101/2024.12.13.628352
  arxiv: null
  title: Unprecedented female mutation bias in aye-ayes
  year: 2024
  resolved: true
- doi: 10.21203/rs.3.rs-9624485/v1
  arxiv: null
  title: 'Aye-Aye Optimizer (AAO): A Bio-Inspired Metaheuristic Algorithm Based on
    the Percussive Foraging Strategy'
  year: 2026
  resolved: true
- doi: 10.1096/fasebj.2018.32.1_supplement.780.7
  arxiv: null
  title: Neurovasculature of the Upper Extremity in the Aye-aye, Daubentonia madagascariensis
  year: 2018
  resolved: true
tags:
- reach
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'NEW to the library: grepping brick names for tap/acoustic/percussive/sonic
  returns nothing, so there is no sensing-before-reach brick yet; the closest are
  the reach bricks blk_crevice_wedging_tapered_probe_tip, blk_reciprocating_segmented_insertion_probe
  and blk_follow_the_leader_telescoping_gap_entry, which enter gaps blind. The brick
  is a stiff-core slender tapping finger (PETG or PLA rod, TPU overmoulded tip) on
  a driven hinge, paired with a contact-micphone or Hall taxel in the pad (the library
  already has pad_pocket). print_scale_mm [100,150] mm is the whole probe finger for
  a cobot gripper, set by the rq85_finger/palm mount spacing and the 150 mm print
  cap; bio_scale_mm is NOT from the sources - none of the abstracts or texts I had
  gives a millimetre dimension, so [70,120] mm is my order-of-magnitude estimate for
  the third digit of a large lemur and must be re-checked in the Masurkar and Kivkar
  full texts. fdm_evidence and other_print_evidence are empty on purpose: Masurkar
  states a hardware model was built to simulate the finger motion, but the abstract
  does not say it was printed or by what process, so I record it as design precedent
  only, not print evidence. Confidence 0.6 because the print is easy but the acoustic
  contrast depends on the host gripper''s sensing, not on the brick. The AAO paper
  is a metaheuristic, useful here only as confirmation of the three-step tap-listen-extract
  sequence; it contains no mechanics data.'
provenance:
  query: aye-aye third finger foraging
  seed: c013
  source: openalex
  worker: c013
  batch: 2
---

# Percussive tap-scanning slender digit

Organism: Daubentonia madagascariensis (aye-aye).

Structure. A single ultra-slender, elongated third digit with only two mobile links, swung from a very mobile digit root so its small tip strikes the substrate alone while the rest of the hand stays clear. Masurkar reproduced its envelope with a two-link arm model and a matching hardware mock-up.

Function. The animal taps a branch or trunk repeatedly and listens between taps; a change in the reverberation tells it that a hollow gallery with larvae lies under the bark, so it only spends effort gouging where food actually is. Wang et al. describe the taps as how the aye-aye 'echolocates' for burrowing insects.

Mechanism. The digit acts as a slender impactor: high slenderness concentrates the strike into a small contact patch, and its low mass lets the joint drive it at a steady rhythm with little reaction load on the hand. Hollow versus solid substrate returns different reverberation, which is read between taps. Masurkar treats the finger as an active acoustic actuator for tap-testing non-destructive evaluation and derives its Lagrangian two-link kinematics from tracked joint angles and tip trajectories, then replays them on a hardware model.

Scale: organism 70 to 120 mm; proposed brick 100 to 150 mm.

References:
- Aye-aye middle finger kinematic modeling and motion tracking during tap-scanning (2023), doi:10.1016/j.birob.2023.100134
- Unprecedented female mutation bias in aye-ayes (2024), doi:10.1101/2024.12.13.628352
- Aye-Aye Optimizer (AAO): A Bio-Inspired Metaheuristic Algorithm Based on the Percussive Foraging Strategy (2026), doi:10.21203/rs.3.rs-9624485/v1
- Neurovasculature of the Upper Extremity in the Aye-aye, Daubentonia madagascariensis (2018), doi:10.1096/fasebj.2018.32.1_supplement.780.7

Notes. NEW to the library: grepping brick names for tap/acoustic/percussive/sonic returns nothing, so there is no sensing-before-reach brick yet; the closest are the reach bricks blk_crevice_wedging_tapered_probe_tip, blk_reciprocating_segmented_insertion_probe and blk_follow_the_leader_telescoping_gap_entry, which enter gaps blind. The brick is a stiff-core slender tapping finger (PETG or PLA rod, TPU overmoulded tip) on a driven hinge, paired with a contact-micphone or Hall taxel in the pad (the library already has pad_pocket). print_scale_mm [100,150] mm is the whole probe finger for a cobot gripper, set by the rq85_finger/palm mount spacing and the 150 mm print cap; bio_scale_mm is NOT from the sources - none of the abstracts or texts I had gives a millimetre dimension, so [70,120] mm is my order-of-magnitude estimate for the third digit of a large lemur and must be re-checked in the Masurkar and Kivkar full texts. fdm_evidence and other_print_evidence are empty on purpose: Masurkar states a hardware model was built to simulate the finger motion, but the abstract does not say it was printed or by what process, so I record it as design precedent only, not print evidence. Confidence 0.6 because the print is easy but the acoustic contrast depends on the host gripper's sensing, not on the brick. The AAO paper is a metaheuristic, useful here only as confirmation of the three-step tap-listen-extract sequence; it contains no mechanics data.
