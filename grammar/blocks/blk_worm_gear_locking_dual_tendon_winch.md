---
id: blk_worm_gear_locking_dual_tendon_winch
name: Worm-gear locking dual tendon winch
organism: Homo sapiens (skeletal muscle-tendon unit; the source builds this module
  on Hill's 1938 three-element muscle model, its own stated analogy)
structure: One bracket holds two hollow-cup DC motors, each with a planetary reducer
  and a worm gear that winds a 0.76 mm multi-braided tungsten cable, with a preloaded
  spring in series and pulleys shaped to keep their lubricant. Twelve of these units
  drive the whole hand; the joint-angle reading comes from a Hall-effect sensor at
  0.1 degree resolution on every actively controlled joint.
function: 'Turns motor rotation into tendon pull that holds without power: about 150
  N continuous pull per unit after the reduction and capstan, for roughly 6 W. Joint
  torque is estimated from motor current, cable and joint position and velocity, and
  temperature, giving force errors below 0.2 N and 31.19 per cent lower joint torques
  than PID in multi-object grasping while collisions overload nothing.'
mechanism: Motor current, cable length and velocity, and spring pre-load stand in
  for Hill's contractile, series-elastic and parallel-elastic elements, so an external
  load stretches the spring and produces passive force that the controller can read.
  The worm stage's self-locking lead angle blocks back-drive of the cable, holding
  tendon tension as a static lock; the series spring keeps the cable taut and makes
  compliance physical rather than software-only.
bio_scale_mm:
- 30.0
- 260.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- tendon
- passive
parameters:
- name: tendon diameter
  min: 0.76
  max: 0.76
  unit: mm
  note: multi-braided tungsten cable; unit inferred, the source text prints only the
    number
- name: tendon tensile strength
  min: 650
  max: 650
  unit: MPa
  note: unit inferred from the source's stripped text
- name: continuous tendon pull
  min: 150
  max: 150
  unit: N
  note: per muscle unit after reduction and capstan
- name: power per muscle unit
  min: 6
  max: 6
  unit: W
  note: unit inferred; hand runs 65 C internally after 24 h
- name: motors per bracket
  min: 2
  max: 2
  unit: count
  note: dual-drive artificial muscle, chosen to fit palm space
- name: locking stage
  min: null
  max: null
  unit: null
  note: worm gear selected to raise static locking capability, plus planetary reducer
- name: joint angle sensor resolution
  min: 0.1
  max: 0.1
  unit: deg
  note: Hall-effect angle sensor, chosen because it works inside a tight joint
- name: driver card
  min: 24
  max: 58
  unit: mm
  note: 24 x 58 x 8 mm automotive-MCU driver; the brick would host it
references:
- doi: null
  arxiv: '2511.03481'
  title: Development of the Bioinspired Tendon-Driven DexHand 021 with Proprioceptive
    Compliance Control
  year: 2025
  resolved: true
- doi: null
  arxiv: '2504.21585'
  title: Multi-Goal Dexterous Hand Manipulation using Probabilistic Model-based Reinforcement
    Learning
  year: 2025
  resolved: true
tags:
- grasp
- lock
- stiffen
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: the same series-elastic idea as blk_muscle_tendon_series_elastic_joint
  and blk_golgi_tendon_organ_series_elastic_force / blk_golgi_tendon_organ_current_based_force
  (I add measured numbers: sub-0.2 N force estimation, 31.19 per cent torque reduction),
  and it is the inverse of blk_backdrivable_low_ratio_joint_module because it deliberately
  refuses back-drive; closest brick shape is blk_joint_cartridge_with_band_and_encoder.
  Adds a printed-build argument, not a printed build: nothing here is FDM, all parts
  are machined, so both evidence lists are empty. The printable part is the winch
  bracket, capstan and spring anchor at 30-70 mm in PETG or PLA; a printed worm thread
  driving a printed worm wheel is the weak point (wear and a leaky lock), so I lowered
  confidence accordingly. Second reference is the GC-PMPC abstract, which independently
  confirms this hand is cable-driven with 12 active DoFs and 5 tactile sensors and
  can rotate a die in hand. bio_scale_mm is my estimate of a human forearm muscle-tendon
  unit; the source gives no specimen size. No embedded instructions in the fetched
  text; the paper page carries a CC BY-NC-ND 4.0 licence line, so all wording here
  is original.'
provenance:
  query: DexHand
  seed: v014
  source: arxiv
  worker: v014
  batch: 2
---

# Worm-gear locking dual tendon winch

Organism: Homo sapiens (skeletal muscle-tendon unit; the source builds this module on Hill's 1938 three-element muscle model, its own stated analogy).

Structure. One bracket holds two hollow-cup DC motors, each with a planetary reducer and a worm gear that winds a 0.76 mm multi-braided tungsten cable, with a preloaded spring in series and pulleys shaped to keep their lubricant. Twelve of these units drive the whole hand; the joint-angle reading comes from a Hall-effect sensor at 0.1 degree resolution on every actively controlled joint.

Function. Turns motor rotation into tendon pull that holds without power: about 150 N continuous pull per unit after the reduction and capstan, for roughly 6 W. Joint torque is estimated from motor current, cable and joint position and velocity, and temperature, giving force errors below 0.2 N and 31.19 per cent lower joint torques than PID in multi-object grasping while collisions overload nothing.

Mechanism. Motor current, cable length and velocity, and spring pre-load stand in for Hill's contractile, series-elastic and parallel-elastic elements, so an external load stretches the spring and produces passive force that the controller can read. The worm stage's self-locking lead angle blocks back-drive of the cable, holding tendon tension as a static lock; the series spring keeps the cable taut and makes compliance physical rather than software-only.

Scale: organism 30 to 260 mm; proposed brick 30 to 70 mm.

References:
- Development of the Bioinspired Tendon-Driven DexHand 021 with Proprioceptive Compliance Control (2025), arXiv:2511.03481
- Multi-Goal Dexterous Hand Manipulation using Probabilistic Model-based Reinforcement Learning (2025), arXiv:2504.21585

Notes. Overlap: the same series-elastic idea as blk_muscle_tendon_series_elastic_joint and blk_golgi_tendon_organ_series_elastic_force / blk_golgi_tendon_organ_current_based_force (I add measured numbers: sub-0.2 N force estimation, 31.19 per cent torque reduction), and it is the inverse of blk_backdrivable_low_ratio_joint_module because it deliberately refuses back-drive; closest brick shape is blk_joint_cartridge_with_band_and_encoder. Adds a printed-build argument, not a printed build: nothing here is FDM, all parts are machined, so both evidence lists are empty. The printable part is the winch bracket, capstan and spring anchor at 30-70 mm in PETG or PLA; a printed worm thread driving a printed worm wheel is the weak point (wear and a leaky lock), so I lowered confidence accordingly. Second reference is the GC-PMPC abstract, which independently confirms this hand is cable-driven with 12 active DoFs and 5 tactile sensors and can rotate a die in hand. bio_scale_mm is my estimate of a human forearm muscle-tendon unit; the source gives no specimen size. No embedded instructions in the fetched text; the paper page carries a CC BY-NC-ND 4.0 licence line, so all wording here is original.
