---
id: blk_cam_driven_expandable_claw_drive
name: Cam-driven expandable claw drive
organism: Mecynorhina torquata (flower beetle), spreading pretarsal claws actuated
  by a single tarsal tendon
structure: 'Biological side: two claws that spread laterally when the one claw-retractor
  tendon loads, mounted on a tarsus the same tendon bends. Robotic side: a geared
  motor turning a crank carrying a cam, a four-bar linkage (crank 5 mm, connecting
  rod 15 mm, rocker 13 mm, rack 17 mm, cam 11 mm) and a cable-and-pulley run through
  two holes on both sides of a 20 mm tarsus to a 4.5 mm claw pair.'
function: Converts one continuous rotation into a cyclic bend-and-spread so a centimetre-scale
  foot hooks mesh threads on touchdown and clears them on swing. The 8-cm, 50 g robot
  climbed a 60 deg mesh incline and transition surfaces; a 10-cm hexapod using the
  same cyclic bending tarsus went straight in four gaits and steered in two, tracing
  an S on a 45 deg mesh incline.
mechanism: 'The cam-to-crank phase angle fixes when the cable is pulled, so claw spreading
  and tarsus bending land at set points of the stride instead of needing a second
  actuator. This mirrors the animal: tarsal-muscle EMG starts at 0.60 +/- 0.14 of
  swing time on a 30 deg incline and earlier as the incline steepens, with EMG duration
  unchanged, i.e. phase, not amplitude, carries the adaptation. Against the three
  control variants (unexpandable claw, soft immobile TPU claw, rigid immobile resin
  claw) only the expandable cyclic claw completed steps without sticking, which is
  scored as steps before the first snag out of 9 trials x 9 steps.'
bio_scale_mm:
- 2.0
- 5.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Whole crawling mechanism - chassis, tarsus, claw parts - 'manufactured using 3D
  printing', process not stated; soft claws thermoplastic polyurethane, rigid immobile
  claws photosensitive resin, Wang 2023
- ABS artificial tarsus with cable tendon, resin MSLA on an ANYCUBIC Photon Mono,
  in the same group's companion leg study, Tran-Ngoc 2022
actuation:
- servo
- tendon
- other
parameters:
- name: crank_length_mm
  min: 5
  max: 5
  unit: mm
  note: four-bar Table II (Wang 2023)
- name: connecting_rod_mm
  min: 15
  max: 15
  unit: mm
  note: Table II
- name: rocker_mm
  min: 13
  max: 13
  unit: mm
  note: Table II
- name: rack_mm
  min: 17
  max: 17
  unit: mm
  note: Table II
- name: cam_size_mm
  min: 11
  max: 11
  unit: mm
  note: Table II; its clocking against the crank is the single knob that sets spread-versus-bend
    phase
- name: tarsus_length_mm
  min: 20
  max: 20
  unit: mm
  note: printed tarsus on the 80 x 70 mm, 50 g robot
- name: claw_length_mm
  min: 4.5
  max: 4.5
  unit: mm
  note: printed claw pair length
- name: cable_holes_per_tarsus
  min: 2
  max: 2
  unit: count
  note: two holes on both sides of the tarsus thread the spreading cable; removing
    them (the unexpandable variant) is what made the foot snag
references:
- doi: 10.1109/tmrb.2023.3336966
  arxiv: null
  title: Toward the Smooth Mesh Climbing of a Miniature Robot Using Bioinspired Soft
    and Expandable Claws
  year: 2023
  resolved: true
- doi: 10.1109/icra46639.2022.9812229
  arxiv: null
  title: A beetle-claw inspired miniature mesh climbing robot
  year: 2022
  resolved: true
- doi: 10.1109/robio55434.2022.10011776
  arxiv: null
  title: A beetle-inspired miniature hexapod mesh climbing robot
  year: 2022
  resolved: true
- doi: 10.1088/1748-3190/abb0ca
  arxiv: null
  title: Smooth and slipless walking mechanism inspired by the open–close cycle of
    a beetle claw
  year: 2020
  resolved: true
tags:
- grasp
- lock
- capture
- reach
- clean
confidence: 0.8
status: verified
restricted: false
notes: 'Measured values: robot 80 mm long x 70 mm wide, total mass 50 g (chassis 30
  g, actuators 8.5 g x 2, power board 2 g, control board 1 g); 20 mm tarsi, 4.5 mm
  claws; GA12-N20 geared DC motors 16 x 12 x 10 mm, 150:1 reduction, about 0.02 N
  m, 5 V, 24 counts/cycle hall encoder, ATmega2560 + TB6612FNG on a 33 x 30 mm PCB,
  closed-loop PID to hold gait phase; mesh 2.56 x 2.56 mm square; climbs 60 deg mesh
  and transition surfaces; companion ICRA 2022 machine climbed 30 deg mesh at 26.18
  mm/s (0.3 body length/s) and 37.5 mm/s on a 55 deg rough slope; beetle snout-vent
  55.3 +/- 2.6 mm, mass 5.7 +/- 1.0 g; EMG moment-ratio 0.60 +/- 0.14 at 30 deg (N
  = 7, n = 94), Pearson 0.88 (p<0.05) for EMG moment against swing time (N = 5, n
  = 342); success rate defined as steps before snag / total steps over 9 repeats of
  9 steps. NO FDM EVIDENCE: the paper says only ''3D printing'', and although the
  soft claw is TPU and the rigid one photosensitive resin, the process per part is
  not stated, so nothing goes in fdm_evidence per the brief rule - an FDM TPU 95A
  print of the same claw is the obvious open test. Overlaps: route (blk_monofilament_tendon_in_printed_canals,
  blk_cable_wraps_over_phalangeal_pulley) already owns cable-through-printed-holes
  and printed pulley bosses, and pad_microspine owns the sprung hook array; this card''s
  distinct contribution is the cam/four-bar TIMING insert that derives ''open on touchdown,
  closed on swing'' from one continuously rotating output, plus the measured four-bar
  lengths above. Deliberately kept apart from the first card, which is the hook and
  its gating rule; this one is the drive that generates the cycle. Relevance to the
  cleaning brief: the same spread-and-catch is how a hooked tip would grip a loop,
  hem or mesh edge and release it on lift without dragging.'
provenance:
  query: beetle claw inspired robot
  seed: c030
  source: openalex
  worker: c030
  batch: 4
---

# Cam-driven expandable claw drive

Organism: Mecynorhina torquata (flower beetle), spreading pretarsal claws actuated by a single tarsal tendon.

Structure. Biological side: two claws that spread laterally when the one claw-retractor tendon loads, mounted on a tarsus the same tendon bends. Robotic side: a geared motor turning a crank carrying a cam, a four-bar linkage (crank 5 mm, connecting rod 15 mm, rocker 13 mm, rack 17 mm, cam 11 mm) and a cable-and-pulley run through two holes on both sides of a 20 mm tarsus to a 4.5 mm claw pair.

Function. Converts one continuous rotation into a cyclic bend-and-spread so a centimetre-scale foot hooks mesh threads on touchdown and clears them on swing. The 8-cm, 50 g robot climbed a 60 deg mesh incline and transition surfaces; a 10-cm hexapod using the same cyclic bending tarsus went straight in four gaits and steered in two, tracing an S on a 45 deg mesh incline.

Mechanism. The cam-to-crank phase angle fixes when the cable is pulled, so claw spreading and tarsus bending land at set points of the stride instead of needing a second actuator. This mirrors the animal: tarsal-muscle EMG starts at 0.60 +/- 0.14 of swing time on a 30 deg incline and earlier as the incline steepens, with EMG duration unchanged, i.e. phase, not amplitude, carries the adaptation. Against the three control variants (unexpandable claw, soft immobile TPU claw, rigid immobile resin claw) only the expandable cyclic claw completed steps without sticking, which is scored as steps before the first snag out of 9 trials x 9 steps.

Scale: organism 2 to 5 mm; proposed brick 20 to 80 mm.

Other print evidence (not FDM):
- Whole crawling mechanism - chassis, tarsus, claw parts - 'manufactured using 3D printing', process not stated; soft claws thermoplastic polyurethane, rigid immobile claws photosensitive resin, Wang 2023
- ABS artificial tarsus with cable tendon, resin MSLA on an ANYCUBIC Photon Mono, in the same group's companion leg study, Tran-Ngoc 2022

References:
- Toward the Smooth Mesh Climbing of a Miniature Robot Using Bioinspired Soft and Expandable Claws (2023), doi:10.1109/tmrb.2023.3336966
- A beetle-claw inspired miniature mesh climbing robot (2022), doi:10.1109/icra46639.2022.9812229
- A beetle-inspired miniature hexapod mesh climbing robot (2022), doi:10.1109/robio55434.2022.10011776
- Smooth and slipless walking mechanism inspired by the open–close cycle of a beetle claw (2020), doi:10.1088/1748-3190/abb0ca

Notes. Measured values: robot 80 mm long x 70 mm wide, total mass 50 g (chassis 30 g, actuators 8.5 g x 2, power board 2 g, control board 1 g); 20 mm tarsi, 4.5 mm claws; GA12-N20 geared DC motors 16 x 12 x 10 mm, 150:1 reduction, about 0.02 N m, 5 V, 24 counts/cycle hall encoder, ATmega2560 + TB6612FNG on a 33 x 30 mm PCB, closed-loop PID to hold gait phase; mesh 2.56 x 2.56 mm square; climbs 60 deg mesh and transition surfaces; companion ICRA 2022 machine climbed 30 deg mesh at 26.18 mm/s (0.3 body length/s) and 37.5 mm/s on a 55 deg rough slope; beetle snout-vent 55.3 +/- 2.6 mm, mass 5.7 +/- 1.0 g; EMG moment-ratio 0.60 +/- 0.14 at 30 deg (N = 7, n = 94), Pearson 0.88 (p<0.05) for EMG moment against swing time (N = 5, n = 342); success rate defined as steps before snag / total steps over 9 repeats of 9 steps. NO FDM EVIDENCE: the paper says only '3D printing', and although the soft claw is TPU and the rigid one photosensitive resin, the process per part is not stated, so nothing goes in fdm_evidence per the brief rule - an FDM TPU 95A print of the same claw is the obvious open test. Overlaps: route (blk_monofilament_tendon_in_printed_canals, blk_cable_wraps_over_phalangeal_pulley) already owns cable-through-printed-holes and printed pulley bosses, and pad_microspine owns the sprung hook array; this card's distinct contribution is the cam/four-bar TIMING insert that derives 'open on touchdown, closed on swing' from one continuously rotating output, plus the measured four-bar lengths above. Deliberately kept apart from the first card, which is the hook and its gating rule; this one is the drive that generates the cycle. Relevance to the cleaning brief: the same spread-and-catch is how a hooked tip would grip a loop, hem or mesh edge and release it on lift without dragging.
