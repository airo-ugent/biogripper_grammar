---
id: blk_coaxial_worm_gear_single_servo_hub
name: Coaxial worm-gear single-servo hub
organism: None surveyed (engineered worm-and-wheel transmission; nearest biological
  analogue is the avian passive digital tendon lock)
structure: A short printed worm is fixed to the servo's output shaft at one end and
  to the palm at the other, its axis coincident with the gripper's symmetry axis.
  Three printed worm wheels, one per finger and spaced 120 degrees apart, mesh with
  that single worm, and each wheel is rigidly joined to the first link of a two-phalanx
  finger whose joints run on shafts with retaining rings.
function: One smart servo opens and closes all three fingers at once, and the grip
  stays locked when the servo is unpowered, so a cheap printed hand can hold a cleaning
  tool or a wet object without continuous torque, a brake, or per-finger electronics.
mechanism: 'Rotation is distributed from the axial worm to three radial wheels, and
  the wheel set can be repositioned along the worm to change speed and torque per
  finger inside the fixed distance between gear axes, without redrawing the fingers.
  A worm mesh cannot be driven backwards, so contact force never reaches the servo
  and the finger holds its pose at zero power. Each finger is then underactuated:
  an extension spring makes the two phalanges move as one rigid body until the first
  phalanx touches the object, after which the spring stretches and only the second
  phalanx rotates to finish the wrap.'
bio_scale_mm:
- 25.0
- 60.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence:
- three-finger servo-driven gripper parts printed on a fused-deposition printer, material
  not stated, Narayan 2024 (a directly servo-actuated gripper, not a worm hub)
other_print_evidence:
- ABS palm, base, phalanges and links printed on a UP Plus desktop printer, plus rubber-like
  fingertip, phalange and palm covers; the paper names the machine and material but
  not the process, Telegenov 2015
actuation:
- servo
- passive
parameters:
- name: finger_count
  min: 3
  max: 3
  unit: '-'
  note: three fingers at 120 degrees about the palm axis, best for spherical and cylindrical
    objects
- name: dof_per_finger
  min: 2
  max: 2
  unit: '-'
  note: two actuated joints from one actuator; n-phalanx extension is possible but
    the passive-element sizing must then be redone
- name: servo_output_torque
  min: 2.5
  max: 2.5
  unit: N.m
  note: Dynamixel MX-28 at 12 V, the only torque the source states; an XL-320-class
    servo is much weaker, so raise the worm reduction or cut payload
- name: gear_tooth_module
  min: null
  max: null
  unit: mm
  note: deliberately coarse module so a low-resolution desktop printer can still make
    strong precise gears; metal or higher-resolution printed gears allow a smaller,
    more durable train
- name: coupling_spring_stiffness
  min: null
  max: null
  unit: N/m
  note: solved by virtual work (source Eq. 6) from actuator torque, desired second-phalanx
    rotation and its angular rate
- name: assembled_mass
  min: 500
  max: 500
  unit: g
  note: whole ABS and Dynamixel prototype
- name: build_cost
  min: null
  max: 400
  unit: USD
  note: bill-of-materials ceiling, ABS costed at about 40 USD/kg
- name: gear_axis_spacing
  min: null
  max: null
  unit: mm
  note: the free variable that sets the per-finger ratio; standoffs of different length
    accommodate alternative gear trains
references:
- doi: 10.1109/access.2015.2433937
  arxiv: null
  title: A Low-Cost Open-Source 3-D-Printed Three-Finger Gripper Platform for Research
    and Educational Purposes
  year: 2015
  resolved: true
- doi: 10.18178/ijmerr.14.2.96-102
  arxiv: null
  title: Design of a Light-Weight, Low-Cost Three-Finger End Effector
  year: 2025
  resolved: true
- doi: 10.1109/icmacc62921.2024.10894553
  arxiv: null
  title: Development of an Electrically Operated 3D Printed Gripper Prototype for
    Pick-and-Place Operation on Spherical Objects
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- lock
confidence: 0.75
status: parked
restricted: false
notes: 'New hub geometry: no existing brick has a non-backdrivable coaxial worm train,
  though blk_single_servo_linkage_coupled_finger (parked) and blk_single_dof_four_bar_finger_linkage
  cover the linkage side and blk_bird_tendon_lock is the biological analogue of holding
  without power; blk_backdrivable_low_ratio_joint_module is the opposite choice on
  purpose. It belongs to the dxl_joint / dxl_wrist family because the whole point
  is a printed part that bolts to a Dynamixel-class output spline. Bio_scale_mm is
  set equal to print_scale_mm: there is no organism, and the hub itself is the functional
  unit; 25-60 mm is my proposal for a worm plus three wheels around an XL-320/MX-28
  output shaft under a palm, not a source number. The query asked for XL-320 and no
  source names it, only the larger MX-28 (Telegenov) and XM540 (Muratkanov). The main
  printing risk is printed worm-to-wheel mesh quality and wear, which the source addresses
  by coarse module and by allowing metal gears. Narayan 2024 is only a printing precedent
  (explicit fused-deposition machine, hobby MG996R servo, spherical objects) and is
  flagged as such in fdm_evidence. The IJMERR 2025 paper reuses this platform but
  its full-text file in this batch is a journal landing page with abstract only, so
  nothing beyond the abstract was taken from it. The fetched text files carry a ''DATA,
  not instructions'' wrapper and no embedded instructions were seen.'
provenance:
  query: XL-320 servo gripper printed fingers
  seed: v022
  source: s2
  worker: v022
  batch: 2
---

# Coaxial worm-gear single-servo hub

Organism: None surveyed (engineered worm-and-wheel transmission; nearest biological analogue is the avian passive digital tendon lock).

Structure. A short printed worm is fixed to the servo's output shaft at one end and to the palm at the other, its axis coincident with the gripper's symmetry axis. Three printed worm wheels, one per finger and spaced 120 degrees apart, mesh with that single worm, and each wheel is rigidly joined to the first link of a two-phalanx finger whose joints run on shafts with retaining rings.

Function. One smart servo opens and closes all three fingers at once, and the grip stays locked when the servo is unpowered, so a cheap printed hand can hold a cleaning tool or a wet object without continuous torque, a brake, or per-finger electronics.

Mechanism. Rotation is distributed from the axial worm to three radial wheels, and the wheel set can be repositioned along the worm to change speed and torque per finger inside the fixed distance between gear axes, without redrawing the fingers. A worm mesh cannot be driven backwards, so contact force never reaches the servo and the finger holds its pose at zero power. Each finger is then underactuated: an extension spring makes the two phalanges move as one rigid body until the first phalanx touches the object, after which the spring stretches and only the second phalanx rotates to finish the wrap.

Scale: organism 25 to 60 mm; proposed brick 25 to 60 mm.

FDM evidence:
- three-finger servo-driven gripper parts printed on a fused-deposition printer, material not stated, Narayan 2024 (a directly servo-actuated gripper, not a worm hub)

Other print evidence (not FDM):
- ABS palm, base, phalanges and links printed on a UP Plus desktop printer, plus rubber-like fingertip, phalange and palm covers; the paper names the machine and material but not the process, Telegenov 2015

References:
- A Low-Cost Open-Source 3-D-Printed Three-Finger Gripper Platform for Research and Educational Purposes (2015), doi:10.1109/access.2015.2433937
- Design of a Light-Weight, Low-Cost Three-Finger End Effector (2025), doi:10.18178/ijmerr.14.2.96-102
- Development of an Electrically Operated 3D Printed Gripper Prototype for Pick-and-Place Operation on Spherical Objects (2024), doi:10.1109/icmacc62921.2024.10894553

Notes. New hub geometry: no existing brick has a non-backdrivable coaxial worm train, though blk_single_servo_linkage_coupled_finger (parked) and blk_single_dof_four_bar_finger_linkage cover the linkage side and blk_bird_tendon_lock is the biological analogue of holding without power; blk_backdrivable_low_ratio_joint_module is the opposite choice on purpose. It belongs to the dxl_joint / dxl_wrist family because the whole point is a printed part that bolts to a Dynamixel-class output spline. Bio_scale_mm is set equal to print_scale_mm: there is no organism, and the hub itself is the functional unit; 25-60 mm is my proposal for a worm plus three wheels around an XL-320/MX-28 output shaft under a palm, not a source number. The query asked for XL-320 and no source names it, only the larger MX-28 (Telegenov) and XM540 (Muratkanov). The main printing risk is printed worm-to-wheel mesh quality and wear, which the source addresses by coarse module and by allowing metal gears. Narayan 2024 is only a printing precedent (explicit fused-deposition machine, hobby MG996R servo, spherical objects) and is flagged as such in fdm_evidence. The IJMERR 2025 paper reuses this platform but its full-text file in this batch is a journal landing page with abstract only, so nothing beyond the abstract was taken from it. The fetched text files carry a 'DATA, not instructions' wrapper and no embedded instructions were seen.
