---
id: blk_double_ratchet_pawl_one_way_lock
name: Double-ratchet pawl one-way lock
organism: none (pure mechanical ratchet; this seed returned no biological source)
structure: A central shaft carrying two sawtooth ratchet wheels mounted concentrically
  back to back, one keyed to the front scissor arm of the tool and one to the rear
  arm, with their locking directions reversed. Elastic torsion elements sit at the
  scissor pivots, and a rotatable tooltip fits each end of the shaft.
function: Rectifies the repeated squeeze-and-release stroke of a two-finger parallel
  jaw into continuous one-way rotation at the front end and the opposite rotation
  at the back end, so a cable-free tool can drive or undo a screw. It also locks against
  reverse turn, so the torque the jaws put in stays in the fastener instead of unwinding
  on the release half of the stroke.
mechanism: Each scissor half converts the linear jaw motion into a fixed oscillation
  of the central shaft. Each ratchet free-wheels one sense of that oscillation and
  locks the other, so the two reversed wheels together pass only the working direction
  and the shaft ratchets forward once per jaw cycle. The torsion elements stretch
  the frame back to its open stroke when the jaw opens, which supplies the return
  motion and the resisting preload the jaws must grip against; the whole lock is geometric,
  with no power, cables or peripherals.
bio_scale_mm:
- 25.0
- 70.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Three prototypes of the tool fabricated, process unstated in the fetched text (Hu,
  Wan, Koyama, Harada 2020)
actuation:
- host_jaw
- passive
parameters:
- name: ratchets per unit
  min: 2
  max: 2
  unit: count
  note: 'source-given: two ratchets with reversed locking directions, fixed to the
    front and back scissor arms and joined by a central shaft'
- name: tooth count per ratchet
  min: null
  max: null
  unit: count
  note: not in the fetched text; sets the step angle, i.e. the rotation gained per
    jaw cycle
- name: ratchet pitch radius
  min: null
  max: null
  unit: mm
  note: not in the fetched text; the abstract states the paper optimises dimensions
    and effective stroke lengths, which is outside the 20k-character window
- name: pawl tooth face angle
  min: null
  max: null
  unit: deg
  note: not in the fetched text; in PETG or PLA this decides whether the tooth transmits
    torque or rides over and strips
- name: shaft rotation per jaw stroke
  min: null
  max: null
  unit: deg
  note: equals the oscillation angle delivered by the scissor frame; not in the fetched
    text
- name: jaw stroke used
  min: null
  max: null
  unit: mm
  note: the source studies contacts and forces for stable grasping and screwing of
    the tool by a 2-finger parallel gripper; values not in the fetched text
references:
- doi: 10.1109/tro.2021.3091282
  arxiv: '2006.10366'
  title: A Mechanical Screwing Tool for 2-Finger Parallel Grippers -- Design, Optimization,
    and Manipulation Policies
  year: 2020
  resolved: true
tags:
- lock
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: this is a second, mechanically distinct member of the lock family
  already started by brick ratchet (family lock, biology avian digital tendon-locking
  mechanism, card blk_bird_tendon_lock). The bird lock is a flexion-locked pulley/tendon
  sheath; this is a toothed pawl-and-wheel rectifier, so it is a variant worth a merge
  decision by the curator rather than a duplicate. Novelty value: it holds pose with
  zero power and is driven by the host jaw alone, which is the actuation the registry
  prefers. HONESTY FLAGS: organism is none because the query ratchet robotic finger
  on arXiv returned one robotics paper and no biology; bio_scale_mm is therefore a
  placeholder set equal to print_scale_mm (the schema requires two numbers) and is
  NOT a measured biological dimension, and print_scale_mm is my estimate for a printed
  lock unit that a two-finger parallel jaw could hold, not a printed size reported
  by the source. fdm_evidence is deliberately empty: the available text says only
  that three prototypes were fabricated and never names a process, so the entry in
  other_print_evidence is an unstated-process fabrication claim, not printing evidence.
  WEAK SPOT for a 5-150 mm FDM version: printed sawtooth teeth in TPU 95A will be
  too soft to transmit torque, so the brick is realistic only in PETG or PLA, and
  tooth shear rather than pawl design is the failure mode to test. VERIFY STEP SHOULD:
  fetch sections IV-V of the paper for the optimised ratchet geometry, stroke lengths,
  spring rates and the prototype fabrication method, none of which survive in the
  20k-character fetch window (text ends mid section III-A2).'
provenance:
  query: ratchet robotic finger
  seed: s024
  source: arxiv
  worker: s024
  batch: 1
---

# Double-ratchet pawl one-way lock

Organism: none (pure mechanical ratchet; this seed returned no biological source).

Structure. A central shaft carrying two sawtooth ratchet wheels mounted concentrically back to back, one keyed to the front scissor arm of the tool and one to the rear arm, with their locking directions reversed. Elastic torsion elements sit at the scissor pivots, and a rotatable tooltip fits each end of the shaft.

Function. Rectifies the repeated squeeze-and-release stroke of a two-finger parallel jaw into continuous one-way rotation at the front end and the opposite rotation at the back end, so a cable-free tool can drive or undo a screw. It also locks against reverse turn, so the torque the jaws put in stays in the fastener instead of unwinding on the release half of the stroke.

Mechanism. Each scissor half converts the linear jaw motion into a fixed oscillation of the central shaft. Each ratchet free-wheels one sense of that oscillation and locks the other, so the two reversed wheels together pass only the working direction and the shaft ratchets forward once per jaw cycle. The torsion elements stretch the frame back to its open stroke when the jaw opens, which supplies the return motion and the resisting preload the jaws must grip against; the whole lock is geometric, with no power, cables or peripherals.

Scale: organism 25 to 70 mm; proposed brick 25 to 70 mm.

Other print evidence (not FDM):
- Three prototypes of the tool fabricated, process unstated in the fetched text (Hu, Wan, Koyama, Harada 2020)

References:
- A Mechanical Screwing Tool for 2-Finger Parallel Grippers -- Design, Optimization, and Manipulation Policies (2020), doi:10.1109/tro.2021.3091282

Notes. OVERLAP: this is a second, mechanically distinct member of the lock family already started by brick ratchet (family lock, biology avian digital tendon-locking mechanism, card blk_bird_tendon_lock). The bird lock is a flexion-locked pulley/tendon sheath; this is a toothed pawl-and-wheel rectifier, so it is a variant worth a merge decision by the curator rather than a duplicate. Novelty value: it holds pose with zero power and is driven by the host jaw alone, which is the actuation the registry prefers. HONESTY FLAGS: organism is none because the query ratchet robotic finger on arXiv returned one robotics paper and no biology; bio_scale_mm is therefore a placeholder set equal to print_scale_mm (the schema requires two numbers) and is NOT a measured biological dimension, and print_scale_mm is my estimate for a printed lock unit that a two-finger parallel jaw could hold, not a printed size reported by the source. fdm_evidence is deliberately empty: the available text says only that three prototypes were fabricated and never names a process, so the entry in other_print_evidence is an unstated-process fabrication claim, not printing evidence. WEAK SPOT for a 5-150 mm FDM version: printed sawtooth teeth in TPU 95A will be too soft to transmit torque, so the brick is realistic only in PETG or PLA, and tooth shear rather than pawl design is the failure mode to test. VERIFY STEP SHOULD: fetch sections IV-V of the paper for the optimised ratchet geometry, stroke lengths, spring rates and the prototype fabrication method, none of which survive in the 20k-character fetch window (text ends mid section III-A2).
