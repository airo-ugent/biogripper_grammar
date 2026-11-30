---
id: blk_shared_servo_adjacent_finger_pair
name: Shared-servo adjacent finger pair
organism: Homo sapiens (juncta tendinum slips coupling digits 3-5 of extensor digitorum)
structure: Two neighbouring fingers whose tendons are tied to the same servo horn,
  each finger still an underactuated chain of DIP, PIP and MCP joints (InMoov adds
  a CMC joint at the ring and little fingers) pulled by its own line.
function: Cuts actuator count, mass and forearm volume while still producing a wrap-around
  grasp of objects from golf-ball to tennis-ball size and of irregular shapes.
mechanism: 'With the pair driven as one, both fingers close in tandem and whichever
  meets the object first stops while the other continues, so contact load redistributes
  without sensing. Measured tendon displacements in four affordable FDM hands give
  the rule for which fingers may be paired: the highest tendon-pair correlations are
  between long fingers and are greater for adjacent fingers, and two principal components
  explain close to or more than 80 per cent of the variance in every hand tested,
  so one actuator per coupled pair costs little dexterity. The extreme case is one
  forearm servo for 14 DOF (Limbitless); the measured cost is a grasping ability of
  only 48-57 per cent of the human hand, worst where the thumb cannot oppose.'
bio_scale_mm:
- 80.0
- 95.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence:
- IMMA, Limbitless, Dextrus v2.0 and InMoov hands printed by FDM and tendon-coupled,
  PLA / PLA-Soft / NinjaFlex / Filaflex / Ninjaflex at 25-40 per cent infill, Llop-Harillo
  2020
- five-finger PLA hand with ring and little fingers tied to one servo, Desai 2022
other_print_evidence:
- 3D-printed anthropomorphic hand actuated by SG90 servos through tendons, average
  system latency under 45 ms, process unstated, Kanani 2026
- 3D-printed prosthesis structures with servo actuation inspired by InMoov and Ada
  Hand, validated with ten users, process unstated, Cid 2025
actuation:
- servo
- tendon
parameters:
- name: degrees of freedom per degree of actuation
  min: 14
  max: 17
  unit: count
  note: 14 DOF / 1 DoA Limbitless, 15/5 Dextrus, 15/6 IMMA, 17/5 InMoov (Llop-Harillo
    2020 Table 1)
- name: fingers sharing one servo
  min: 1
  max: 2
  unit: count
  note: Desai 2022 pairs ring and little for lack of forearm space
- name: servos or linear actuators per hand
  min: 1
  max: 7
  unit: count
  note: 1 servo, 5 servos, 5 Actuonix PQ12-63:1 linear actuators across the tested
    hands; 7 claimed in Desai 2022
- name: principal components of tendon motion
  min: 2
  max: 2
  unit: count
  note: explain >=80 per cent of variance in all four hands
- name: grasping ability versus human hand
  min: 48
  max: 57
  unit: '%'
  note: Anthropomorphic Hand Assessment Protocol score, IMMA highest
- name: hand width at metacarpal heads
  min: 80
  max: 95
  unit: mm
  note: span across the coupled finger pair, source-reported
- name: total hand mass
  min: 131
  max: 201.5
  unit: g
  note: PLA-only InMoov heaviest at 201.5 g
references:
- doi: 10.3389/fnbot.2020.00057
  arxiv: null
  title: Grasping Ability and Motion Synergies in Affordable Tendon-Driven Prosthetic
    Hands Controlled by Able-Bodied Subjects
  year: 2020
  resolved: true
- doi: 10.22214/ijraset.2022.40870
  arxiv: null
  title: Low Cost Design of 3D Printed Prosthetic Hand with IR Sensor
  year: 2022
  resolved: true
- doi: 10.1109/chilecon66915.2025.11476516
  arxiv: null
  title: 'Inexpensive Robotic Hand Prosthesis Controlled by EMG Signals: Design, Implementation
    and Functional Validation'
  year: 2025
  resolved: true
- doi: 10.69968/ijisem.2026v5i2260-268
  arxiv: null
  title: Design and Development of a 3D-Printed Gesture Controlled Robotic Hand Using
    EMG Signals
  year: 2026
  resolved: true
tags:
- grasp
- wrap
confidence: 0.8
status: merged
restricted: false
notes: 'Overlap: strong with ''Human finger inter-joint coupling synergy'', ''Intertendinous
  coupling of finger synergies'', ''Human finger underactuated tendon coupling'',
  ''Equal-displacement tendon coupling slider'', ''Non-stretch branching tendon coupling''
  and ''Whiffletree tendon differential'', and it is the measurement side of the parked
  brick ''Single-servo linkage-coupled finger joints''. What it adds is printed evidence
  with numbers: DOF/DoA ratios and the two-PC / 80 per cent rule for grouping fingers,
  plus adjacent-long-finger pairing, which no existing card quantifies. Doubt: the
  synergy result comes from able-bodied subjects pulling tendons by hand, not from
  servo closed-loop performance, so pairing is justified for posture but not for force
  control. print_scale_mm 40-90 mm is one printed finger of a two-finger coupled brick
  at cobot-gripper scale, taken from the source''s anthropometric hand (184-200 mm).
  Kanani 2026 looks like a low-quality venue (its reference list contains implausible
  placeholder-style author names); used only for the servo-and-tendon topology claim.'
provenance:
  query: InMoov hand MG996R servo tendon printed
  seed: v024
  source: s2
  worker: v024
  batch: 2
---

# Shared-servo adjacent finger pair

Organism: Homo sapiens (juncta tendinum slips coupling digits 3-5 of extensor digitorum).

Structure. Two neighbouring fingers whose tendons are tied to the same servo horn, each finger still an underactuated chain of DIP, PIP and MCP joints (InMoov adds a CMC joint at the ring and little fingers) pulled by its own line.

Function. Cuts actuator count, mass and forearm volume while still producing a wrap-around grasp of objects from golf-ball to tennis-ball size and of irregular shapes.

Mechanism. With the pair driven as one, both fingers close in tandem and whichever meets the object first stops while the other continues, so contact load redistributes without sensing. Measured tendon displacements in four affordable FDM hands give the rule for which fingers may be paired: the highest tendon-pair correlations are between long fingers and are greater for adjacent fingers, and two principal components explain close to or more than 80 per cent of the variance in every hand tested, so one actuator per coupled pair costs little dexterity. The extreme case is one forearm servo for 14 DOF (Limbitless); the measured cost is a grasping ability of only 48-57 per cent of the human hand, worst where the thumb cannot oppose.

Scale: organism 80 to 95 mm; proposed brick 40 to 90 mm.

FDM evidence:
- IMMA, Limbitless, Dextrus v2.0 and InMoov hands printed by FDM and tendon-coupled, PLA / PLA-Soft / NinjaFlex / Filaflex / Ninjaflex at 25-40 per cent infill, Llop-Harillo 2020
- five-finger PLA hand with ring and little fingers tied to one servo, Desai 2022

Other print evidence (not FDM):
- 3D-printed anthropomorphic hand actuated by SG90 servos through tendons, average system latency under 45 ms, process unstated, Kanani 2026
- 3D-printed prosthesis structures with servo actuation inspired by InMoov and Ada Hand, validated with ten users, process unstated, Cid 2025

References:
- Grasping Ability and Motion Synergies in Affordable Tendon-Driven Prosthetic Hands Controlled by Able-Bodied Subjects (2020), doi:10.3389/fnbot.2020.00057
- Low Cost Design of 3D Printed Prosthetic Hand with IR Sensor (2022), doi:10.22214/ijraset.2022.40870
- Inexpensive Robotic Hand Prosthesis Controlled by EMG Signals: Design, Implementation and Functional Validation (2025), doi:10.1109/chilecon66915.2025.11476516
- Design and Development of a 3D-Printed Gesture Controlled Robotic Hand Using EMG Signals (2026), doi:10.69968/ijisem.2026v5i2260-268

Notes. Overlap: strong with 'Human finger inter-joint coupling synergy', 'Intertendinous coupling of finger synergies', 'Human finger underactuated tendon coupling', 'Equal-displacement tendon coupling slider', 'Non-stretch branching tendon coupling' and 'Whiffletree tendon differential', and it is the measurement side of the parked brick 'Single-servo linkage-coupled finger joints'. What it adds is printed evidence with numbers: DOF/DoA ratios and the two-PC / 80 per cent rule for grouping fingers, plus adjacent-long-finger pairing, which no existing card quantifies. Doubt: the synergy result comes from able-bodied subjects pulling tendons by hand, not from servo closed-loop performance, so pairing is justified for posture but not for force control. print_scale_mm 40-90 mm is one printed finger of a two-finger coupled brick at cobot-gripper scale, taken from the source's anthropometric hand (184-200 mm). Kanani 2026 looks like a low-quality venue (its reference list contains implausible placeholder-style author names); used only for the servo-and-tendon topology claim.
