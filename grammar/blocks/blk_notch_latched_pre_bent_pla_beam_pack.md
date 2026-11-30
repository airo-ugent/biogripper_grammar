---
id: blk_notch_latched_pre_bent_pla_beam_pack
name: Notch-latched pre-bent PLA beam pack
organism: 'none, trigger handle of a compliant laparoscopic grasper (TiBCLaG): pull-back
  ring, pre-bent I-beams, latching notch, control push-rod'
structure: 'A monolithic planar PLA part whose elastic element is a pack of twelve
  pre-bent single-V beams (the authors call them I-beams): 40 mm long, 1.2 mm thick,
  5 mm wide, tilted 7 deg, one end guided by the pull-ring and the other carrying
  a sliding rod. A separate thin-webbed compliant catch sits over a bump on that rod
  and is the only element allowed to snap through.'
function: The bent beams hold elastic energy so the jaws stay in the chosen open or
  closed state with no continuous hand input, which the authors use to keep constant
  force on the grasped object and stop it slipping. Pulling the ring loads the beams
  and opens the jaws; pressing the trigger releases the stored energy and closes them.
mechanism: 'The beams are guided bistable V-beams loaded transversally over a 5 mm
  stroke, but designed deliberately to stay BELOW their snap-through threshold, because
  snapping them through would dump most of the stored energy and the handle would
  not return. Latching is therefore done by the notch, not by the beams: the notch''s
  own small snap-through creates the second stable state. The authors state that FEM
  cannot locate that snap position or the high-strain-rate energy release, so they
  fixed notch geometry, trigger kinematics and multi-beam displacement sharing by
  printing and testing successive prototypes.'
bio_scale_mm:
- 1.2
- 40.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence:
- Monolithic trigger-induced bistable compliant laparoscopic grasper (trigger, bending
  beams, latch notch and gripper jaws in one part), PLA filament on a Bambu Lab P1S,
  nozzle 220 C, bed 55 C, print speed 400 mm/s, layer height 0.2 mm, 15% infill, printed
  at half scale, Nellikkunnel & Kumar 2026
other_print_evidence: []
actuation:
- other
- passive
parameters:
- name: beam_count
  min: 6
  max: 12
  unit: count
  note: 12 beams chosen for the trigger; total ring force = (TEBC double-V force /
    2) x number of beams for a single-V 'I-beam'
- name: beam_length_mm
  min: 20
  max: 40
  unit: mm
  note: 40 mm is the TEBC design value; the printed prototype is the model scaled
    by half, so 20 mm
- name: beam_thickness_mm
  min: 0.6
  max: 1.2
  unit: mm
  note: 1.2 mm design, 0.6 mm at the printed half scale; 6 layers at 0.2 mm layer
    height
- name: beam_width_mm
  min: 2.5
  max: 5
  unit: mm
  note: 5 mm out-of-plane width at design scale
- name: beam_tilt_deg
  min: 7
  max: 7
  unit: deg
  note: only value reported; an angle, so it does NOT scale with the halved geometry
- name: travel_mm
  min: 2.5
  max: 5
  unit: mm
  note: design travel of the guided shuttle end; 2.5 mm on the half-scale print
- name: latch_release_force_N
  min: 21.6
  max: 21.6
  unit: N
  note: TEBC model value for the design geometry at 5 mm travel, against a design
    target of order 20 N; this is a computed value, not a measurement, and no snap
    time is reported
- name: infill_pct
  min: 15
  max: 15
  unit: '%'
  note: as printed; supports were avoided by designing the part planar because support
    removal from thin features damages them
references:
- doi: 10.1115/1.4072356
  arxiv: '2603.18559'
  title: 'TiBCLaG: Hybrid design approach for a trigger-induced bistable compliant
    laparoscopic grasper'
  year: 2026
  resolved: true
tags:
- lock
- grasp
- stiffen
confidence: 0.72
status: parked
restricted: false
notes: 'Values from the source: 12 beams at 40 x 5 x 1.2 mm, tilt 7 deg, travel 5
  mm, TEBC force 21.6 N (target order 20 N); FDM PLA on Bambu Lab P1S at 220/55 C,
  400 mm/s, 0.2 mm layers, 15% infill, printed half scale; device sized to fit a 200
  mm build envelope; authors report reliable bistable actuation but no snap force
  or snap time measurement inside the 20k-character window I have. Snap-time gap:
  explicitly not measured in the text I read. print_scale_mm 20-80 mm chosen from
  the two printed/scaled geometries in the paper (20 mm half-scale beam, 40 mm design
  beam) so a brick is a finger-length strip with 0.6-1.2 mm walls at 0.2 mm layers;
  the 200 mm full instrument is out of brick scale. Overlap: new latch geometry, not
  one of the four library snap mechanisms (hummingbird-jaw PVC clamp, spherical rim,
  sea-anemone pin dome, helical origami coil) - those all snap the elastic element
  itself, whereas here the beams are kept below snap-through and a notch latches them.
  Closest existing bricks are return_strip (printed TPU hinge finger return, single-servo
  spring-return tendon finger) which is an un-latched antagonist with pretension 0-30
  N and 2-5 mm thickness, so this card adds a latched PLA variant plus the design
  inequality that keeps the beam out of snap-through, and ratchet / intervertebral
  (bird tendon lock, brittle-star boss lock) which are positive locks rather than
  elastic-beam latches. Doubt: PLA rather than PETG, and the authors halved their
  model precisely to avoid quantifying loads, so the 21.6 N must be re-derived, not
  copied, for a real cobot brick.'
provenance:
  query: bistable beam gripper
  seed: s004
  source: arxiv
  worker: s004
  batch: 4
---

# Notch-latched pre-bent PLA beam pack

Organism: none, trigger handle of a compliant laparoscopic grasper (TiBCLaG): pull-back ring, pre-bent I-beams, latching notch, control push-rod.

Structure. A monolithic planar PLA part whose elastic element is a pack of twelve pre-bent single-V beams (the authors call them I-beams): 40 mm long, 1.2 mm thick, 5 mm wide, tilted 7 deg, one end guided by the pull-ring and the other carrying a sliding rod. A separate thin-webbed compliant catch sits over a bump on that rod and is the only element allowed to snap through.

Function. The bent beams hold elastic energy so the jaws stay in the chosen open or closed state with no continuous hand input, which the authors use to keep constant force on the grasped object and stop it slipping. Pulling the ring loads the beams and opens the jaws; pressing the trigger releases the stored energy and closes them.

Mechanism. The beams are guided bistable V-beams loaded transversally over a 5 mm stroke, but designed deliberately to stay BELOW their snap-through threshold, because snapping them through would dump most of the stored energy and the handle would not return. Latching is therefore done by the notch, not by the beams: the notch's own small snap-through creates the second stable state. The authors state that FEM cannot locate that snap position or the high-strain-rate energy release, so they fixed notch geometry, trigger kinematics and multi-beam displacement sharing by printing and testing successive prototypes.

Scale: organism 1.2 to 40 mm; proposed brick 20 to 80 mm.

FDM evidence:
- Monolithic trigger-induced bistable compliant laparoscopic grasper (trigger, bending beams, latch notch and gripper jaws in one part), PLA filament on a Bambu Lab P1S, nozzle 220 C, bed 55 C, print speed 400 mm/s, layer height 0.2 mm, 15% infill, printed at half scale, Nellikkunnel & Kumar 2026

References:
- TiBCLaG: Hybrid design approach for a trigger-induced bistable compliant laparoscopic grasper (2026), doi:10.1115/1.4072356

Notes. Values from the source: 12 beams at 40 x 5 x 1.2 mm, tilt 7 deg, travel 5 mm, TEBC force 21.6 N (target order 20 N); FDM PLA on Bambu Lab P1S at 220/55 C, 400 mm/s, 0.2 mm layers, 15% infill, printed half scale; device sized to fit a 200 mm build envelope; authors report reliable bistable actuation but no snap force or snap time measurement inside the 20k-character window I have. Snap-time gap: explicitly not measured in the text I read. print_scale_mm 20-80 mm chosen from the two printed/scaled geometries in the paper (20 mm half-scale beam, 40 mm design beam) so a brick is a finger-length strip with 0.6-1.2 mm walls at 0.2 mm layers; the 200 mm full instrument is out of brick scale. Overlap: new latch geometry, not one of the four library snap mechanisms (hummingbird-jaw PVC clamp, spherical rim, sea-anemone pin dome, helical origami coil) - those all snap the elastic element itself, whereas here the beams are kept below snap-through and a notch latches them. Closest existing bricks are return_strip (printed TPU hinge finger return, single-servo spring-return tendon finger) which is an un-latched antagonist with pretension 0-30 N and 2-5 mm thickness, so this card adds a latched PLA variant plus the design inequality that keeps the beam out of snap-through, and ratchet / intervertebral (bird tendon lock, brittle-star boss lock) which are positive locks rather than elastic-beam latches. Doubt: PLA rather than PETG, and the authors halved their model precisely to avoid quantifying loads, so the 21.6 N must be re-derived, not copied, for a real cobot brick.
