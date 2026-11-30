---
id: blk_quadruped_pantograph_four_bar_muscle
name: Quadruped pantograph four-bar muscle pathway
organism: Mammalian quadruped hindlimb (cat, as redrawn in Ruppert and Badri-Sproewitz
  2019 fig. 2A)
structure: Quadriceps inserts into the shank through the patella while the gastrocnemius
  crosses knee and ankle, a two-muscle pathway Lombard reduced in 1903 to a four-bar
  and Witte et al. extended to a pantograph of muscle-tendon lines. In the robot the
  biological analogue is a rigid link from the hip segment to the foot segment, held
  parallel to the shank, closing a parallelogram with the femur and shank links.
function: In the animal it routes force from the hip actuator to the foot and ties
  the two lower segments to a common geometry through the stance phase. In the robot
  the rigid coupling leg showed that a two-joint link can be a pure kinematic constraint
  instead of an energy store, at the cost of the posture adaptation the springy leg
  had.
mechanism: The parallelogram forces the hip and ankle angles to be equal, so the system
  has rank two with no spare degree of freedom and its forward kinematics collapse
  to two parameters. Under hip torque the pantograph link only increases the load
  on the hip and foot bearings and cannot change joint angles, which is why the springy
  sibling reorients and it does not. As a printed brick this gives one actuated hinge
  that drags a second hinge to the same angle, exactly the coupling an underactuated
  finger needs to keep a pad pointed at the surface.
bio_scale_mm:
- 150.0
- 408.0
print_scale_mm:
- 35.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Pantograph leg (rigid coupling link version) links and structure, process stated
  only as 'largely made from elements created by rapid prototyping' with no filament
  or resin named, Ruppert and Badri-Sproewitz 2019
actuation:
- servo
- passive
parameters:
- name: coupling link length relative to shank
  min: 1.0
  max: 1.0
  unit: ratio
  note: the parallel segment is drawn equal to and parallel with the shank, which
    is what makes the hip and ankle angles equal
- name: insertion offset from joint axis
  min: 30
  max: 30
  unit: mm
  note: knee-pantograph insertion distance rpk in the source table; the only length
    that sets the parallelogram's phase
- name: driven-to-passive joint angle relationship
  min: 1
  max: 1
  unit: ratio
  note: theta_hip = theta_ankle exactly, the design target a printed four-bar has
    to hold within print tolerance
- name: resting joint angle
  min: 127
  max: 127
  unit: deg
  note: knee and ankle resting angle in the same machine
- name: angular deflection range
  min: 0
  max: 35
  unit: deg
  note: the rigid link adds no compliance of its own; distal motion comes only from
    the driven joint, and 35 deg is the knee cam limit given for the same leg
- name: hard stop at each passive joint
  min: 1
  max: 1
  unit: boolean as count
  note: both ankle and knee carry a hard stop to prevent over-extension; print it
    into the brick rather than adding bump stops
- name: leg mass achieved
  min: 0.88
  max: 0.91
  unit: kg
  note: pantograph leg 0.88 kg versus 0.91 kg with the spring link, i.e. the coupling
    costs almost nothing
- name: printed coupling link length
  min: 35
  max: 80
  unit: mm
  note: 'my proposal: long enough to bridge two finger joints and sit outside the
    servo housing'
references:
- doi: 10.3389/fnbot.2019.00064
  arxiv: null
  title: Series Elastic Behavior of Biarticular Muscle-Tendon Structure in a Robotic
    Leg
  year: 2019
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.85
status: verified
restricted: false
notes: 'Second card from the same paper, deliberately split from the elastic version
  because the two are the alternative design choices for dxl_joint: rigid coupling
  versus spring coupling. Overlaps dxl_joint and dxl_wrist (a servo joint whose distal
  hinge is driven geometrically, not by a second motor) and is the closest thing in
  this seed to the rolling-contact / linkage fingers that other dynamixel seeds should
  also surface. Highest confidence in the batch because the brick is two rigid printed
  links plus hinges, printable in PETG or PLA with no elastic element, and the source
  mechanically demonstrated both configurations on one machine. bio_scale_mm again
  carries the robot''s sizes (segment 150 mm, resting leg 408 mm, Table 1), not a
  measured animal specimen. print_scale_mm is my proposal for a link that bridges
  two finger joints. The ''boolean as count'' unit on the hard-stop parameter is a
  placeholder for a yes/no template switch.'
provenance:
  query: biarticular muscle robot joint coupling
  seed: s168
  source: openalex
  worker: s168
  batch: 1
---

# Quadruped pantograph four-bar muscle pathway

Organism: Mammalian quadruped hindlimb (cat, as redrawn in Ruppert and Badri-Sproewitz 2019 fig. 2A).

Structure. Quadriceps inserts into the shank through the patella while the gastrocnemius crosses knee and ankle, a two-muscle pathway Lombard reduced in 1903 to a four-bar and Witte et al. extended to a pantograph of muscle-tendon lines. In the robot the biological analogue is a rigid link from the hip segment to the foot segment, held parallel to the shank, closing a parallelogram with the femur and shank links.

Function. In the animal it routes force from the hip actuator to the foot and ties the two lower segments to a common geometry through the stance phase. In the robot the rigid coupling leg showed that a two-joint link can be a pure kinematic constraint instead of an energy store, at the cost of the posture adaptation the springy leg had.

Mechanism. The parallelogram forces the hip and ankle angles to be equal, so the system has rank two with no spare degree of freedom and its forward kinematics collapse to two parameters. Under hip torque the pantograph link only increases the load on the hip and foot bearings and cannot change joint angles, which is why the springy sibling reorients and it does not. As a printed brick this gives one actuated hinge that drags a second hinge to the same angle, exactly the coupling an underactuated finger needs to keep a pad pointed at the surface.

Scale: organism 150 to 408 mm; proposed brick 35 to 80 mm.

Other print evidence (not FDM):
- Pantograph leg (rigid coupling link version) links and structure, process stated only as 'largely made from elements created by rapid prototyping' with no filament or resin named, Ruppert and Badri-Sproewitz 2019

References:
- Series Elastic Behavior of Biarticular Muscle-Tendon Structure in a Robotic Leg (2019), doi:10.3389/fnbot.2019.00064

Notes. Second card from the same paper, deliberately split from the elastic version because the two are the alternative design choices for dxl_joint: rigid coupling versus spring coupling. Overlaps dxl_joint and dxl_wrist (a servo joint whose distal hinge is driven geometrically, not by a second motor) and is the closest thing in this seed to the rolling-contact / linkage fingers that other dynamixel seeds should also surface. Highest confidence in the batch because the brick is two rigid printed links plus hinges, printable in PETG or PLA with no elastic element, and the source mechanically demonstrated both configurations on one machine. bio_scale_mm again carries the robot's sizes (segment 150 mm, resting leg 408 mm, Table 1), not a measured animal specimen. print_scale_mm is my proposal for a link that bridges two finger joints. The 'boolean as count' unit on the hard-stop parameter is a placeholder for a yes/no template switch.
