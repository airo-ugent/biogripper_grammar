---
id: blk_chirality_preserving_kresling_twist
name: Chirality-preserving Kresling twist-length self-sensing stack
organism: None in source (Kresling origami crease pattern); the introduction only
  compares octopus and inchworm climbing
structure: Six Kresling crease units printed as one soft tube in TPE Shore 83A, with
  rigid printed PLA support rings bonded between every pair of units so the hexagonal
  cross-section cannot collapse radially. The chamber terminus couples to a bearing
  inner ring through printed bolted connectors, a miniature angle encoder sits on
  that bearing, and each foot carries a pair of silicone Shore 45A suction cups.
function: Because contraction and twist map one-to-one, the actuator reads its own
  length from the encoder and the mapping stays valid as payload changes, so the robot
  holds curved and sharp-angle paths (0.5 per cent error on the horizontal, 3 per
  cent on a wall) while carrying 500 g on a 210 g body. Two modules joined in series
  make ground-to-wall transitions, and the chambers keep working past 20,000 cycles.
mechanism: Vacuum at -80 kPa unfolds the crease pattern, shortening the tube by up
  to 60 per cent and twisting it by a matching angle; the insert rings force that
  motion to be purely axial and the twist sign stays constant through the stack because
  every unit has the same chirality. Differing vacuum levels across three parallel
  actuators give either pure contraction or omnidirectional bending, and inverse kinematics
  turns the measured twist back into length for closed-loop control. Detachment comes
  from bending the whole module off the surface rather than peeling the cup, which
  is why the cups are duplicated per foot to resist distortion.
bio_scale_mm:
- 80.0
- 130.0
print_scale_mm:
- 50.0
- 100.0
fdm_evidence: []
other_print_evidence:
- Kresling origami chambers printed in TPE Shore 83A with the remaining rigid parts
  printed in PLA, and silicone (Shore 45A) suction cups prepared separately; the fetched
  text says '3D printed' and names no printer or filament process, Fan 2025
actuation:
- vacuum
- pneumatic
parameters:
- name: contraction ratio
  min: 60
  max: 60
  unit: percent
  note: at -80 kPa drive
- name: drive pressure
  min: -80
  max: -80
  unit: kPa
  note: vacuum, not positive pressure
- name: stall actuation force
  min: 3
  max: 3
  unit: kg
  note: reported per actuator
- name: cycle life
  min: 20000
  max: 20000
  unit: cycles
  note: reported service life of the printed chamber
- name: units in series per actuator
  min: 6
  max: 6
  unit: count
  note: chirality-preserving stack; one encoder per actuator
- name: soft wall hardness
  min: 83
  max: 83
  unit: Shore A
  note: TPE 83A chosen over TPU 95A for fewer wall imperfections
- name: foot cup hardness
  min: 45
  max: 45
  unit: Shore A
  note: silicone suction cup, dual per foot
- name: payload to body mass
  min: 210
  max: 500
  unit: g
  note: 2.4x body weight carried on a vertical surface
references:
- doi: 10.1002/advs.202510382
  arxiv: null
  title: 'SPARC: A Soft, Proprioceptive, Agile Robot for 3D Climbing and Exploration
    with Precise Trajectory Following'
  year: 2025
  resolved: true
tags:
- conform
- adhere
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'Off the assigned class; kept because it hard-numbers an existing brick family.
  Overlap with blk_kresling_contract_twist_telescoping, blk_conical_kresling_omnidirectional_bending
  and blk_self_sensing_origami_tpu_bending_chamber - what this reference adds is performance
  evidence for a printed chamber (60 per cent contraction at -80 kPa, 3 kg force,
  20,000 cycles) plus two design details worth stealing: rigid insert rings between
  units to stop radial collapse, and exploiting the twist instead of suppressing it
  so one sensor gives length. It also carries a printing lesson that applies to our
  own thin-wall TPU bricks: TPE 83A was picked over TPU 95A because lower hardness
  and better melt fluidity gave fewer wall imperfections and better airtightness,
  so expect airtightness, not geometry, to be the failure mode on a printed elastomer
  chamber. bio_scale_mm is my estimate, not a source number - no length appears in
  the fetched text (Kresling dimensions are in the paper''s Fig. S8 and Table S1,
  beyond the 20,000-character cap); 80-130 mm is what I would expect for a six-unit
  chamber making 3 kg and lifting 500 g, and print_scale_mm is a deliberate downscale
  to a wrist or finger segment. Suction adhesion is vacuum, so only the origami structure,
  not the foot, transfers to the vacuum-free classes.'
provenance:
  query: 3D printed microspine array climbing robot
  seed: p012
  source: s2
  worker: p012
  batch: 3
---

# Chirality-preserving Kresling twist-length self-sensing stack

Organism: None in source (Kresling origami crease pattern); the introduction only compares octopus and inchworm climbing.

Structure. Six Kresling crease units printed as one soft tube in TPE Shore 83A, with rigid printed PLA support rings bonded between every pair of units so the hexagonal cross-section cannot collapse radially. The chamber terminus couples to a bearing inner ring through printed bolted connectors, a miniature angle encoder sits on that bearing, and each foot carries a pair of silicone Shore 45A suction cups.

Function. Because contraction and twist map one-to-one, the actuator reads its own length from the encoder and the mapping stays valid as payload changes, so the robot holds curved and sharp-angle paths (0.5 per cent error on the horizontal, 3 per cent on a wall) while carrying 500 g on a 210 g body. Two modules joined in series make ground-to-wall transitions, and the chambers keep working past 20,000 cycles.

Mechanism. Vacuum at -80 kPa unfolds the crease pattern, shortening the tube by up to 60 per cent and twisting it by a matching angle; the insert rings force that motion to be purely axial and the twist sign stays constant through the stack because every unit has the same chirality. Differing vacuum levels across three parallel actuators give either pure contraction or omnidirectional bending, and inverse kinematics turns the measured twist back into length for closed-loop control. Detachment comes from bending the whole module off the surface rather than peeling the cup, which is why the cups are duplicated per foot to resist distortion.

Scale: organism 80 to 130 mm; proposed brick 50 to 100 mm.

Other print evidence (not FDM):
- Kresling origami chambers printed in TPE Shore 83A with the remaining rigid parts printed in PLA, and silicone (Shore 45A) suction cups prepared separately; the fetched text says '3D printed' and names no printer or filament process, Fan 2025

References:
- SPARC: A Soft, Proprioceptive, Agile Robot for 3D Climbing and Exploration with Precise Trajectory Following (2025), doi:10.1002/advs.202510382

Notes. Off the assigned class; kept because it hard-numbers an existing brick family. Overlap with blk_kresling_contract_twist_telescoping, blk_conical_kresling_omnidirectional_bending and blk_self_sensing_origami_tpu_bending_chamber - what this reference adds is performance evidence for a printed chamber (60 per cent contraction at -80 kPa, 3 kg force, 20,000 cycles) plus two design details worth stealing: rigid insert rings between units to stop radial collapse, and exploiting the twist instead of suppressing it so one sensor gives length. It also carries a printing lesson that applies to our own thin-wall TPU bricks: TPE 83A was picked over TPU 95A because lower hardness and better melt fluidity gave fewer wall imperfections and better airtightness, so expect airtightness, not geometry, to be the failure mode on a printed elastomer chamber. bio_scale_mm is my estimate, not a source number - no length appears in the fetched text (Kresling dimensions are in the paper's Fig. S8 and Table S1, beyond the 20,000-character cap); 80-130 mm is what I would expect for a six-unit chamber making 3 kg and lifting 500 g, and print_scale_mm is a deliberate downscale to a wrist or finger segment. Suction adhesion is vacuum, so only the origami structure, not the foot, transfers to the vacuum-free classes.
