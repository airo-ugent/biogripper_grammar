---
id: blk_tendon_passing_hollow_axis_servo_wrist
name: Tendon-passing hollow-axis servo wrist
organism: Homo sapiens (radiocarpal joint with flexor tendons crossing it)
structure: A rotatable wrist link bored on its own axis, so the finger tendons run
  from the forearm motors straight through the pivot into the palm; the palm base
  cylinder is press-fitted directly onto the servo output spline and carries a small
  horizontal ridge at its outside base.
function: Gives a printed hand one wrist axis of actively controlled rotation without
  adding a second actuator or a separate tendon termination, while the tendons still
  reach every fingertip.
mechanism: 'Press-fitting removes the gear stage that a hobby servo forces: with a
  standard +/-90 deg servo, a 2.5:1 printed gear pair only yields about 36 deg of
  wrist turn, and the printed gear teeth warped enough to mesh badly, so the direct
  shaft fit was preferred and gives about +/-90 deg. The bore has to be big enough
  for the whole tendon bundle, which bottlenecks the tendons and concentrates stress
  in the small section at the palm base (an early model snapped there until extra
  material was added around the base); the ridge transfers lateral load into the outer
  shell. Rotating the wrist about 180 deg twists and overlaps the parallel tendons
  and entangles them, so travel is limited by the tendon path rather than by the motor.'
bio_scale_mm:
- 30.0
- 45.0
print_scale_mm:
- 25.0
- 45.0
fdm_evidence:
- five-finger prosthetic hand with tendon-passing rotatable wrist and socket, PLA,
  Desai 2022 (the same paper reports FDM-printed ABS gears that warped at the teeth)
- four anthropomorphic tendon hands printed by FDM on a Colido X3045, each fitted
  with an added wrist supplement to mount the test adaptor, PLA / PLA-Soft / NinjaFlex
  / Filaflex, Llop-Harillo 2020
other_print_evidence: []
actuation:
- servo
- tendon
parameters:
- name: wrist travel achieved by direct press-fit
  min: 90
  max: 180
  unit: deg
  note: the paper quotes +/-90 deg for the press-fit design and 180 deg as the point
    where tendons twist and entangle
- name: wrist travel through a printed 2.5:1 gear pair
  min: 36
  max: 36
  unit: deg
  note: rejected option; limited by the +/-90 deg stop of a standard servo
- name: driving-to-driven gear diameter ratio attempted
  min: 2.5
  max: 2.5
  unit: ratio
  note: small gear pressed onto the servo shaft; abandoned because printed teeth warped
- name: tendon diameter through the bore
  min: 0.8
  max: 0.8
  unit: mm
  note: nylon monofilament tendon of the four FDM hands in Llop-Harillo 2020; bore
    must clear the bundle of these
- name: hand length of the host anthropomorphic hand
  min: 184
  max: 200
  unit: mm
  note: Llop-Harillo 2020 Table 1, wrist-scale context
- name: servo count in the forearm
  min: 5
  max: 7
  unit: count
  note: InMoov 5 servos in the forearm (Llop-Harillo 2020); 7 servos claimed in Desai
    2022
references:
- doi: 10.22214/ijraset.2022.40870
  arxiv: null
  title: Low Cost Design of 3D Printed Prosthetic Hand with IR Sensor
  year: 2022
  resolved: true
- doi: 10.3389/fnbot.2020.00057
  arxiv: null
  title: Grasping Ability and Motion Synergies in Affordable Tendon-Driven Prosthetic
    Hands Controlled by Able-Bodied Subjects
  year: 2020
  resolved: true
tags:
- reach
- grasp
- conform
confidence: 0.72
status: merged
restricted: false
notes: 'Overlap: closest existing bricks are ''Spring-return single-tendon wrist'',
  ''Belt-driven transverse wrist joint'', ''Scotch-yoke spring-centred wrist mount''
  and ''Parallel carpal shell with hollow bore''; adds a printed-evidence servo-side
  variant of the library brick dxl_wrist (family wrist, sources blk_coaxial_direct_driven_thumb_cmc).
  New content is the failure-mode pair: the bore is a stress raiser that snapped in
  testing, and tendon twist caps rotation. No geometry numbers are published for the
  hub or bore, so bio_scale_mm (human wrist region) is an estimate from the source-reported
  anthropomorphic hand length of 184-200 mm; print_scale_mm 25-45 mm is the hub outer
  diameter needed to clear a 4-6 tendon bundle around an MG996R-class spline at cobot
  scale. Source quality is low (student journal, OCR-garbled, internal inconsistency:
  abstract says 18 DOF with 7 servos, conclusion says 16 DOF with five actuators);
  treat the numbers as design hints, not measurements. No embedded instructions were
  found in the fetched text.'
provenance:
  query: InMoov hand MG996R servo tendon printed
  seed: v024
  source: s2
  worker: v024
  batch: 2
---

# Tendon-passing hollow-axis servo wrist

Organism: Homo sapiens (radiocarpal joint with flexor tendons crossing it).

Structure. A rotatable wrist link bored on its own axis, so the finger tendons run from the forearm motors straight through the pivot into the palm; the palm base cylinder is press-fitted directly onto the servo output spline and carries a small horizontal ridge at its outside base.

Function. Gives a printed hand one wrist axis of actively controlled rotation without adding a second actuator or a separate tendon termination, while the tendons still reach every fingertip.

Mechanism. Press-fitting removes the gear stage that a hobby servo forces: with a standard +/-90 deg servo, a 2.5:1 printed gear pair only yields about 36 deg of wrist turn, and the printed gear teeth warped enough to mesh badly, so the direct shaft fit was preferred and gives about +/-90 deg. The bore has to be big enough for the whole tendon bundle, which bottlenecks the tendons and concentrates stress in the small section at the palm base (an early model snapped there until extra material was added around the base); the ridge transfers lateral load into the outer shell. Rotating the wrist about 180 deg twists and overlaps the parallel tendons and entangles them, so travel is limited by the tendon path rather than by the motor.

Scale: organism 30 to 45 mm; proposed brick 25 to 45 mm.

FDM evidence:
- five-finger prosthetic hand with tendon-passing rotatable wrist and socket, PLA, Desai 2022 (the same paper reports FDM-printed ABS gears that warped at the teeth)
- four anthropomorphic tendon hands printed by FDM on a Colido X3045, each fitted with an added wrist supplement to mount the test adaptor, PLA / PLA-Soft / NinjaFlex / Filaflex, Llop-Harillo 2020

References:
- Low Cost Design of 3D Printed Prosthetic Hand with IR Sensor (2022), doi:10.22214/ijraset.2022.40870
- Grasping Ability and Motion Synergies in Affordable Tendon-Driven Prosthetic Hands Controlled by Able-Bodied Subjects (2020), doi:10.3389/fnbot.2020.00057

Notes. Overlap: closest existing bricks are 'Spring-return single-tendon wrist', 'Belt-driven transverse wrist joint', 'Scotch-yoke spring-centred wrist mount' and 'Parallel carpal shell with hollow bore'; adds a printed-evidence servo-side variant of the library brick dxl_wrist (family wrist, sources blk_coaxial_direct_driven_thumb_cmc). New content is the failure-mode pair: the bore is a stress raiser that snapped in testing, and tendon twist caps rotation. No geometry numbers are published for the hub or bore, so bio_scale_mm (human wrist region) is an estimate from the source-reported anthropomorphic hand length of 184-200 mm; print_scale_mm 25-45 mm is the hub outer diameter needed to clear a 4-6 tendon bundle around an MG996R-class spline at cobot scale. Source quality is low (student journal, OCR-garbled, internal inconsistency: abstract says 18 DOF with 7 servos, conclusion says 16 DOF with five actuators); treat the numbers as design hints, not measurements. No embedded instructions were found in the fetched text.
