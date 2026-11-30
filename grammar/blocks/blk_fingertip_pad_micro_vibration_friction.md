---
id: blk_fingertip_pad_micro_vibration_friction
name: Fingertip pad micro-vibration friction gate
organism: Homo sapiens (human fingertip pad sliding over a held surface)
structure: The finger pad is a thin friction-ridged skin layer stretched over a soft
  pulp cushion, so a tangential load builds as elastic shear in the skin until the
  interface reaches its friction limit and slips. A small oscillation superimposed
  at that interface - physiological tremor in a person, an eccentric-mass motor under
  the pad in the robot - makes the contact alternate rapidly between stick and slip.
function: It lets a person slide, pivot or release an object without changing grip
  force, the way a phone is rotated between the fingers by fine force control rather
  than by a second joint. For a gripper it turns one clamp degree of freedom into
  a continuously adjustable friction, so a held sheet can be fed, pivoted or released
  while the jaw never moves.
mechanism: Rapid stick-slip transitions lower the time-averaged friction wrench at
  the contact, which is equivalent to modulating the gripping force while the normal
  load stays fixed. The wrench a patch can carry splits between force and moment according
  to the patch's equivalent radius, so the induced sliding direction follows from
  contact geometry alone and is insensitive to the actual friction coefficient and
  clamp force. Short on-off pulses therefore gate the pad between sticking and creeping,
  with pulse length setting how far the object travels.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 15.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- other
- passive
parameters:
- name: Equivalent contact-patch radius
  min: 4
  max: 12
  unit: mm
  note: enters the model as the equivalent radius of a uniform-pressure patch; the
    source gives no number, so this is our proposed pad range
- name: Vibration duty cycle (pulse on-time)
  min: 0
  max: 100
  unit: '%'
  note: modulation is by how long the vibration is applied; short pulses keep the
    slip quasi-static
- name: Fingertip kinetic friction force
  min: 0.14
  max: 1.43
  unit: N
  note: fingerpad-parallel force range a friction display was built to cover for pad
    kinetic friction (de Jong)
- name: Contact oscillation bandwidth
  min: 1
  max: 1000
  unit: Hz
  note: accurate mechanical wave output up to 1000 Hz spans the fingertip vibration-perception
    band (de Jong)
- name: In-hand reconfiguration accuracy achieved
  min: null
  max: 6
  unit: mm
  note: final positioning errors below 6 mm reported across planar objects (Yi and
    Fazeli)
- name: Vibrated face thickness
  min: null
  max: null
  unit: mm
  note: 'direction only: friction-reduction performance falls as the vibrating plate
    thickens and rises as its Young''s modulus and density fall (Xu et al.)'
references:
- doi: null
  arxiv: '2506.10923'
  title: 'Vib2Move: In-Hand Object Reconfiguration via Fingertip Micro-Vibrations'
  year: 2025
  resolved: true
- doi: 10.1109/toh.2020.3013287
  arxiv: '1912.08377'
  title: How the Mechanical Properties and Thickness of Glass Affect TPaD Performance
  year: 2019
  resolved: true
- doi: null
  arxiv: '2502.08471'
  title: Computed fingertip touch for the instrumental control of musical sound with
    an excursion on the computed retinal afterimage
  year: 2025
  resolved: true
- doi: null
  arxiv: '2003.13165'
  title: In-Hand Object-Dynamics Inference using Tactile Fingertips
  year: 2020
  resolved: true
tags:
- grasp
- wipe
- clean
- reach
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: nearest library bricks are blk_friction_ridge_tactile_vibration_skin
  and blk_vibration_fluidized_granular_penetration (vibration to lower resistance,
  but at a penetration tip, not a grip pad), plus blk_foamed_tpu_stable_friction_wiping_skin,
  which is the opposite aim - stable friction. Nothing in the library yet gates a
  pad between stick and slip on command, which is the new content. Human pad sizes
  are our estimate; the sources report no anatomy dimensions. Two caveats a curator
  must see: (1) no FDM evidence, because arXiv 2506.10923''s extract ends before the
  hardware section (the file is only 144 lines, cut mid-Section III), so whether their
  fingertip was printed in filament could not be checked; (2) the effect is as much
  electronics as mechanics - the printed part is a thin TPU face that must not damp
  the oscillator, so face thickness and local stiffness need tuning against the mass
  of the motor behind them. arXiv 2003.13165 is cited for the closed-loop idea of
  driving the object until slip is detected, which is how such a pad would be calibrated.'
provenance:
  query: fingertip friction
  seed: g007
  source: arxiv
  worker: g007
  batch: 3
---

# Fingertip pad micro-vibration friction gate

Organism: Homo sapiens (human fingertip pad sliding over a held surface).

Structure. The finger pad is a thin friction-ridged skin layer stretched over a soft pulp cushion, so a tangential load builds as elastic shear in the skin until the interface reaches its friction limit and slips. A small oscillation superimposed at that interface - physiological tremor in a person, an eccentric-mass motor under the pad in the robot - makes the contact alternate rapidly between stick and slip.

Function. It lets a person slide, pivot or release an object without changing grip force, the way a phone is rotated between the fingers by fine force control rather than by a second joint. For a gripper it turns one clamp degree of freedom into a continuously adjustable friction, so a held sheet can be fed, pivoted or released while the jaw never moves.

Mechanism. Rapid stick-slip transitions lower the time-averaged friction wrench at the contact, which is equivalent to modulating the gripping force while the normal load stays fixed. The wrench a patch can carry splits between force and moment according to the patch's equivalent radius, so the induced sliding direction follows from contact geometry alone and is insensitive to the actual friction coefficient and clamp force. Short on-off pulses therefore gate the pad between sticking and creeping, with pulse length setting how far the object travels.

Scale: organism 10 to 20 mm; proposed brick 15 to 30 mm.

References:
- Vib2Move: In-Hand Object Reconfiguration via Fingertip Micro-Vibrations (2025), arXiv:2506.10923
- How the Mechanical Properties and Thickness of Glass Affect TPaD Performance (2019), doi:10.1109/toh.2020.3013287
- Computed fingertip touch for the instrumental control of musical sound with an excursion on the computed retinal afterimage (2025), arXiv:2502.08471
- In-Hand Object-Dynamics Inference using Tactile Fingertips (2020), arXiv:2003.13165

Notes. Overlap: nearest library bricks are blk_friction_ridge_tactile_vibration_skin and blk_vibration_fluidized_granular_penetration (vibration to lower resistance, but at a penetration tip, not a grip pad), plus blk_foamed_tpu_stable_friction_wiping_skin, which is the opposite aim - stable friction. Nothing in the library yet gates a pad between stick and slip on command, which is the new content. Human pad sizes are our estimate; the sources report no anatomy dimensions. Two caveats a curator must see: (1) no FDM evidence, because arXiv 2506.10923's extract ends before the hardware section (the file is only 144 lines, cut mid-Section III), so whether their fingertip was printed in filament could not be checked; (2) the effect is as much electronics as mechanics - the printed part is a thin TPU face that must not damp the oscillator, so face thickness and local stiffness need tuning against the mass of the motor behind them. arXiv 2003.13165 is cited for the closed-loop idea of driving the object until slip is detected, which is how such a pad would be calibrated.
