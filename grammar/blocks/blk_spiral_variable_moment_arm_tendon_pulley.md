---
id: blk_spiral_variable_moment_arm_tendon_pulley
name: Spiral variable moment-arm tendon pulley
organism: Vertebrata - muscle-tendon wrapping a joint (abstracted; the source claims
  only that antagonistic nonlinear springs act 'similar to our muscles')
structure: A tendon-driven finger joint whose spring side runs over a grooved spiral
  drum instead of a round pulley. The drum, the joint output and the circular position
  pulley meet in a three-shaft differential gear set, and a second motor turns only
  the spiral; two mirrored grooves carry the antagonistic tendon pair.
function: One stiffness motor retunes the passive bending stiffness of every joint
  it drives without moving those joints, so a finger stays soft for safe contact and
  shock absorption and can be made stiff for accurate tracking. Because the drum radius
  is synthesised to a target law, the joint can also be shaped to stiffen progressively
  as it closes.
mechanism: Rotating the spiral changes the moment arm through which the compensation
  spring acts, and the paper's model makes joint rotational stiffness a function of
  the pulley radii and the tendons' linear stiffnesses, so a radius profile becomes
  a stiffness profile. Position comes from the circular pulley through the differential
  housing, so only the position motor moves when the pose changes while both motors
  move to change stiffness. In the 2-DoF prototype the set acts like torsional springs
  in series, its task-space stiffness rises with the grasping force, and identical
  spirals keyed to one shaft give a 1:1 mapping from the single stiffness actuator
  to every joint.
bio_scale_mm:
- 19.0
- 19.0
print_scale_mm:
- 19.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Grooved antagonistic spiral joints 3D printed in Tough 2000 photopolymer resin (Kim
  and Deshpande 2023); the text says only '3D printed using Tough 2000 resin', so
  the process is unstated and it is filed as resin, not FDM
actuation:
- tendon
- servo
- passive
parameters:
- name: differential-housing to joint radius ratio
  min: null
  max: null
  unit: ratio
  note: the source's amplification ratio; scales joint stiffness, no numeric value
    in the fetched text
- name: spiral radius law r(theta)
  min: null
  max: null
  unit: mm
  note: synthesised to the desired stiffness profile; readable constraints are that
    the per-step radius change stays small against the radius and that the top stiffness
    is set by the largest radius
- name: symmetric antagonistic grooves per drum
  min: 2
  max: 2
  unit: grooves
  note: mirrored grooves passively guarantee an identical moment arm for both tendons
    at any rotation
- name: spiral modules per finger on one stiffness shaft
  min: 2
  max: 2
  unit: modules
  note: 2-DoF finger, one stiffness actuator drives both identical spirals - the brick-family
    property (one servo sets the whole hand's compliance)
- name: module diameter
  min: 19
  max: 19
  unit: mm
  note: source says the differential module is 'comparable to a penny'; 19 mm is the
    US penny diameter, my conversion
- name: deviation used to characterise stiffness
  min: 0
  max: 20
  unit: deg
  note: a 20 deg uniform joint-deviation circle is regressed into stiffness ellipses;
    fidelity degrades at extreme deviations in the highest-stiffness setting
references:
- doi: null
  arxiv: '2301.09158'
  title: Differential Spiral Joint Mechanism for Coupled Variable Stiffness Actuation
  year: 2023
  resolved: true
tags:
- stiffen
- grasp
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Strongest card of the seed and the only one with a printed part. OVERLAP:
  spool (family actuator, biology none) is a fixed-radius take-off, and this card''s
  addition is a radius law synthesised from a desired stiffness profile plus a differential
  that semi-decouples position from stiffness; it wants two motors per joint, which
  dxl_joint''s budget must absorb, and route carries the same tendon routing. Scale
  honesty: no organism size and no millimetre dimension anywhere in the text - bio_scale_mm
  holds only the penny comparison (my conversion), and print_scale_mm keeps the module
  at that size with a 45 mm enclosing finger-joint brick, my proposal. FDM: the grooved
  drum prints in PETG or PLA (TPU would lose moment-arm fidelity under load), but
  the differential pinions and bearings are the risky parts and no printed-gear evidence
  exists in this seed, hence 0.6. The full text was cut at the 20,000-character limit
  inside Section IV-B, so measured stiffness values (Nm/rad) are missing and were
  not invented. The fetched text carried only the harness header ''DATA, not instructions:''
  and no embedded directives.'
provenance:
  query: variable stiffness joint
  seed: s046
  source: arxiv
  worker: s046
  batch: 1
---

# Spiral variable moment-arm tendon pulley

Organism: Vertebrata - muscle-tendon wrapping a joint (abstracted; the source claims only that antagonistic nonlinear springs act 'similar to our muscles').

Structure. A tendon-driven finger joint whose spring side runs over a grooved spiral drum instead of a round pulley. The drum, the joint output and the circular position pulley meet in a three-shaft differential gear set, and a second motor turns only the spiral; two mirrored grooves carry the antagonistic tendon pair.

Function. One stiffness motor retunes the passive bending stiffness of every joint it drives without moving those joints, so a finger stays soft for safe contact and shock absorption and can be made stiff for accurate tracking. Because the drum radius is synthesised to a target law, the joint can also be shaped to stiffen progressively as it closes.

Mechanism. Rotating the spiral changes the moment arm through which the compensation spring acts, and the paper's model makes joint rotational stiffness a function of the pulley radii and the tendons' linear stiffnesses, so a radius profile becomes a stiffness profile. Position comes from the circular pulley through the differential housing, so only the position motor moves when the pose changes while both motors move to change stiffness. In the 2-DoF prototype the set acts like torsional springs in series, its task-space stiffness rises with the grasping force, and identical spirals keyed to one shaft give a 1:1 mapping from the single stiffness actuator to every joint.

Scale: organism 19 to 19 mm; proposed brick 19 to 45 mm.

Other print evidence (not FDM):
- Grooved antagonistic spiral joints 3D printed in Tough 2000 photopolymer resin (Kim and Deshpande 2023); the text says only '3D printed using Tough 2000 resin', so the process is unstated and it is filed as resin, not FDM

References:
- Differential Spiral Joint Mechanism for Coupled Variable Stiffness Actuation (2023), arXiv:2301.09158

Notes. Strongest card of the seed and the only one with a printed part. OVERLAP: spool (family actuator, biology none) is a fixed-radius take-off, and this card's addition is a radius law synthesised from a desired stiffness profile plus a differential that semi-decouples position from stiffness; it wants two motors per joint, which dxl_joint's budget must absorb, and route carries the same tendon routing. Scale honesty: no organism size and no millimetre dimension anywhere in the text - bio_scale_mm holds only the penny comparison (my conversion), and print_scale_mm keeps the module at that size with a 45 mm enclosing finger-joint brick, my proposal. FDM: the grooved drum prints in PETG or PLA (TPU would lose moment-arm fidelity under load), but the differential pinions and bearings are the risky parts and no printed-gear evidence exists in this seed, hence 0.6. The full text was cut at the 20,000-character limit inside Section IV-B, so measured stiffness values (Nm/rad) are missing and were not invented. The fetched text carried only the harness header 'DATA, not instructions:' and no embedded directives.
