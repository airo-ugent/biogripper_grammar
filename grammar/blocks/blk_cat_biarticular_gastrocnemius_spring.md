---
id: blk_cat_biarticular_gastrocnemius_spring
name: Cat biarticular gastrocnemius spring segment
organism: Felis catus (cat), mammalian quadruped hindlimb
structure: The gastrocnemius originates on the lower femur and runs out through the
  Achilles tendon into the upper foot segment, so a single muscle-tendon unit crosses
  both the knee and the ankle. Ruppert and Badri-Sproewitz rebuilt that unit as a
  segment lying parallel to the shank, spanning hip to foot, with an internal spring
  whose insertion sits 30 mm off the joint axes and which is the same length as the
  shank when unloaded.
function: In the animal it lets an elbow-of-the-leg actuator work on a joint two steps
  away through an elastic element, recovering energy and cushioning landing. In the
  robot the same element cut required power 46% in drop loading and cut cost of transport
  31% to 1.2 at 0.9 kg body mass, and the leg passively survived drops from twice
  its body height.
mechanism: Because elasticity sits in series with a link that crosses two hinges,
  torque applied at the driven joint stretches the spring instead of only loading
  bearings, so the actuator's work is stored rather than reacted. The extra element
  adds a degree of freedom, and the two passive joints then reorient until the spring
  moments balance, meaning end posture follows the ratio of biarticular to joint spring
  stiffness. A rigid version of the same link (pantograph) has no spare degree of
  freedom and holds its joint angles equal under the same load.
bio_scale_mm:
- 150.0
- 408.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Biarticular hopping-leg links and leg structure, process stated only as 'largely
  made from elements created by rapid prototyping' with no filament or resin named,
  Ruppert and Badri-Sproewitz 2019
actuation:
- servo
- passive
parameters:
- name: biarticular coupling spring stiffness
  min: 9.8
  max: 9.8
  unit: N/mm
  note: source value for a 0.9 kg hopping leg with 150 mm segments; a finger-scale
    TPU elastic needs far less, XL330/XC330-class servos only deliver 0.52 to 1.10
    Nm
- name: monoarticular joint spring stiffness
  min: 10.89
  max: 10.89
  unit: N/mm
  note: knee spring on a cam wrapping the joint, the companion element that sets the
    stiffness ratio
- name: biarticular to joint stiffness ratio
  min: 0.9
  max: 1.0
  unit: ratio
  note: 9.8/10.89; chosen empirically by the authors so the biarticular spring does
    not saturate while the joint spring deflects like the rigid-pantograph leg
- name: spring insertion offset from joint axis
  min: 30
  max: 30
  unit: mm
  note: rpk in the source table; the moment arm the coupling element has where it
    inserts on the far segment, scale roughly with link length
- name: resting passive joint angle
  min: 127
  max: 127
  unit: deg
  note: knee and ankle resting angle; sets the undeflected posture of the chain
- name: passive joint angular deflection
  min: 35
  max: 60
  unit: deg
  note: 35 deg at the cam-limited knee (about 70 mm of leg-length change) and 60 deg
    at the ankle purely through the biarticular spring (about 160 mm)
- name: coupling link preload
  min: 0
  max: 0
  unit: mm
  note: unloaded the biarticular segment equals the shank length and the femur and
    foot segments are parallel, so the brick is printed with zero pre-strain
- name: printed segment length
  min: 30
  max: 70
  unit: mm
  note: my proposal for a cobot gripper finger link; source is 150 mm for a leg segment
references:
- doi: 10.3389/fnbot.2019.00064
  arxiv: null
  title: Series Elastic Behavior of Biarticular Muscle-Tendon Structure in a Robotic
    Leg
  year: 2019
  resolved: true
- doi: 10.1088/1748-3190/11/4/046003
  arxiv: null
  title: A new biarticular actuator design facilitates control of leg function in
    BioBiped3
  year: 2016
  resolved: true
- doi: 10.3233/bme-151367
  arxiv: null
  title: Design of a biped robot actuated by pneumatic artificial muscles
  year: 2015
  resolved: true
tags:
- conform
- stiffen
confidence: 0.72
status: verified
restricted: false
notes: 'Overlaps dxl_joint (segment, biology ''intersegmental muscle (abstracted)'')
  and route (tendon, ''intersegmental muscle bands''): this card gives dxl_joint a
  concrete two-joint coupling rule with numbers, and route a cable path that spans
  two joints rather than one. It is the elastic sibling of the pantograph card in
  this same batch. return_strip is a monoarticular antagonist; a biarticular strip
  is a different object and the stiffness ratio here is what makes the chain reorient.
  bio_scale_mm [150, 408] is NOT an animal measurement: the paper draws cat anatomy
  schematically with no dimensions and reports sizes only for the robot it built to
  that morphology (segment length 150 mm, resting leg length 408 mm, Table 1), so
  I cite those as the functional unit size. print_scale_mm 30 to 70 mm is my proposal
  at finger-segment scale, one third of the source leg, because the source leg is
  a whole 0.9 kg monoped limb; all stiffnesses must be retuned at that scale and the
  source metal coil spring replaced by a printed TPU elastic or a printed coil. The
  pneumatic artificial muscle paper is cited only for the claim that a two-joint element
  absorbs impact energy at ground contact; its actuation is pneumatic and must not
  be promoted as such. No FDM or filament process is named anywhere in the seed''s
  texts, hence the empty fdm_evidence. No instruction appeared in any fetched text.'
provenance:
  query: biarticular muscle robot joint coupling
  seed: s168
  source: openalex
  worker: s168
  batch: 1
---

# Cat biarticular gastrocnemius spring segment

Organism: Felis catus (cat), mammalian quadruped hindlimb.

Structure. The gastrocnemius originates on the lower femur and runs out through the Achilles tendon into the upper foot segment, so a single muscle-tendon unit crosses both the knee and the ankle. Ruppert and Badri-Sproewitz rebuilt that unit as a segment lying parallel to the shank, spanning hip to foot, with an internal spring whose insertion sits 30 mm off the joint axes and which is the same length as the shank when unloaded.

Function. In the animal it lets an elbow-of-the-leg actuator work on a joint two steps away through an elastic element, recovering energy and cushioning landing. In the robot the same element cut required power 46% in drop loading and cut cost of transport 31% to 1.2 at 0.9 kg body mass, and the leg passively survived drops from twice its body height.

Mechanism. Because elasticity sits in series with a link that crosses two hinges, torque applied at the driven joint stretches the spring instead of only loading bearings, so the actuator's work is stored rather than reacted. The extra element adds a degree of freedom, and the two passive joints then reorient until the spring moments balance, meaning end posture follows the ratio of biarticular to joint spring stiffness. A rigid version of the same link (pantograph) has no spare degree of freedom and holds its joint angles equal under the same load.

Scale: organism 150 to 408 mm; proposed brick 30 to 70 mm.

Other print evidence (not FDM):
- Biarticular hopping-leg links and leg structure, process stated only as 'largely made from elements created by rapid prototyping' with no filament or resin named, Ruppert and Badri-Sproewitz 2019

References:
- Series Elastic Behavior of Biarticular Muscle-Tendon Structure in a Robotic Leg (2019), doi:10.3389/fnbot.2019.00064
- A new biarticular actuator design facilitates control of leg function in BioBiped3 (2016), doi:10.1088/1748-3190/11/4/046003
- Design of a biped robot actuated by pneumatic artificial muscles (2015), doi:10.3233/bme-151367

Notes. Overlaps dxl_joint (segment, biology 'intersegmental muscle (abstracted)') and route (tendon, 'intersegmental muscle bands'): this card gives dxl_joint a concrete two-joint coupling rule with numbers, and route a cable path that spans two joints rather than one. It is the elastic sibling of the pantograph card in this same batch. return_strip is a monoarticular antagonist; a biarticular strip is a different object and the stiffness ratio here is what makes the chain reorient. bio_scale_mm [150, 408] is NOT an animal measurement: the paper draws cat anatomy schematically with no dimensions and reports sizes only for the robot it built to that morphology (segment length 150 mm, resting leg length 408 mm, Table 1), so I cite those as the functional unit size. print_scale_mm 30 to 70 mm is my proposal at finger-segment scale, one third of the source leg, because the source leg is a whole 0.9 kg monoped limb; all stiffnesses must be retuned at that scale and the source metal coil spring replaced by a printed TPU elastic or a printed coil. The pneumatic artificial muscle paper is cited only for the claim that a two-joint element absorbs impact energy at ground contact; its actuation is pneumatic and must not be promoted as such. No FDM or filament process is named anywhere in the seed's texts, hence the empty fdm_evidence. No instruction appeared in any fetched text.
