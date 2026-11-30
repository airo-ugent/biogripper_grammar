---
id: blk_octopus_arm_hydrostat_enveloping_grasp
name: Octopus arm hydrostat enveloping grasp
organism: Octopus (Octopoda), arm (tentacle) muscular hydrostat, radial, longitudinal
  and oblique muscle arrays
structure: The arm has no skeleton; its interior is a dense array of radial, longitudinal
  and oblique muscle fibres bound by collagenous connective tissue, and about 60 percent
  of the animal's neurons sit in the arms. The robotic version is a three-finger gripper
  whose fingers are flexible fluid chambers that elongate, shorten and bend on inflation
  and deflation.
function: 'The arm performs an enveloping grasp: it stretches out from the root until
  it contacts the object, then covers it until the tips touch and wraps it completely,
  so the animal grasps without knowing the object''s shape, with large changes in
  local rigidity. The gripper is intended for fruit picking, where cushioning and
  even pressure distribution protect fragile skin.'
mechanism: 'The muscle array is essentially incompressible, so the arm holds constant
  volume: shortening longitudinal fibres on one flank must increase diameter there,
  and if one side of the longitudinal muscle shortens against resistance the opposite
  side stretches passively, which bends the arm toward the contracting side while
  the other fibre groups keep the diameter roughly constant. A chamber finger copies
  that coupling - inflation drives elongation or bending and the soft wall conforms
  to whatever it touches, so contact area grows with pressurisation instead of being
  set by geometry.'
bio_scale_mm:
- 20.0
- 200.0
print_scale_mm:
- 50.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- passive
parameters:
- name: finger_count
  min: 3
  max: 3
  unit: count
  note: three identical flexible chamber fingers
- name: grasper_mass
  min: 100.0
  max: 100.0
  unit: g
  note: measured mass of the bionic gripper
- name: payload_mass
  min: 246.5
  max: 350.0
  unit: g
  note: apple masses grasped (sample mean 288.2 g, sd 24.8 g, n=100)
- name: object_diameter
  min: 69.0
  max: 99.0
  unit: mm
  note: apple transverse 69.0-75.0 mm (mean 74.5, sd 3.7) and longitudinal 82.0-99.0
    mm (mean 86.9, sd 3.2)
- name: fruit_shape_index
  min: 0.76
  max: 0.94
  unit: ratio
  note: vertical/horizontal diameter range of the test fruit, i.e. the shape spread
    the wrap must absorb (mean 0.86, sd 0.05)
- name: finger_length
  min: null
  max: null
  unit: mm
  note: not in the part of the paper I read
- name: chamber_wall_thickness
  min: null
  max: null
  unit: mm
  note: not in the part of the paper I read
- name: supply_pressure
  min: null
  max: null
  unit: kPa
  note: described only as low driving air pressure; no value in the text available
    to me
references:
- doi: 10.3390/agriculture11101014
  arxiv: null
  title: An Octopus-Inspired Bionic Flexible Gripper for Apple Grasping
  year: 2021
  resolved: true
tags:
- grasp
- wrap
- conform
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'Measured values in the text I read: gripper mass 100.0 g; grasped apple mass
  246.5-350.0 g (mean 288.2, sd 24.8, cv 0.09); vertical axis diameter 69.0-75.0 mm
  (mean 74.5, sd 3.7, cv 0.05); horizontal axis diameter 82.0-99.0 mm (mean 86.9,
  sd 3.2, cv 0.04); fruit shape index 0.76-0.94 (mean 0.86, cv 0.05); grasping success
  rate 100 percent. No force, pressure or adhesion numbers were in the available portion,
  and the full-text excerpt stops at about 20k characters before the fabrication section,
  so I can put nothing in fdm_evidence: the only 3D-printing statements I read describe
  other groups'' work (e.g. a two-finger printed strawberry-picking gripper), not
  this gripper''s build. That is the main weakness of this card - the mechanism is
  stated, the print evidence is absent. bio_scale_mm 20-200 mm is my estimate for
  the arm section that does the wrapping (no animal dimension reported; the 69.0-99.0
  mm object range is the only hard size datum) and print_scale_mm 50-110 mm follows
  from wrapping a 99 mm object with three fingers. Overlap: log_spiral brick (octopus
  arm, SpiRobs) - this adds the volume-invariance/constant-diameter constraint and
  a measured payload-to-mass ratio of about 2.5-3.5 for a 100 g grasper; tip_bistable,
  pad_bristle, pad_microspine, pad_scales, pad_tread and tip_nail_scoop are untouched
  by this card. No embedded instructions in the fetched text beyond the ''DATA, not
  instructions'' banner.'
provenance:
  query: plant-inspired gripper 3D printed
  seed: c005
  source: openalex
  worker: c005
  batch: 4
---

# Octopus arm hydrostat enveloping grasp

Organism: Octopus (Octopoda), arm (tentacle) muscular hydrostat, radial, longitudinal and oblique muscle arrays.

Structure. The arm has no skeleton; its interior is a dense array of radial, longitudinal and oblique muscle fibres bound by collagenous connective tissue, and about 60 percent of the animal's neurons sit in the arms. The robotic version is a three-finger gripper whose fingers are flexible fluid chambers that elongate, shorten and bend on inflation and deflation.

Function. The arm performs an enveloping grasp: it stretches out from the root until it contacts the object, then covers it until the tips touch and wraps it completely, so the animal grasps without knowing the object's shape, with large changes in local rigidity. The gripper is intended for fruit picking, where cushioning and even pressure distribution protect fragile skin.

Mechanism. The muscle array is essentially incompressible, so the arm holds constant volume: shortening longitudinal fibres on one flank must increase diameter there, and if one side of the longitudinal muscle shortens against resistance the opposite side stretches passively, which bends the arm toward the contracting side while the other fibre groups keep the diameter roughly constant. A chamber finger copies that coupling - inflation drives elongation or bending and the soft wall conforms to whatever it touches, so contact area grows with pressurisation instead of being set by geometry.

Scale: organism 20 to 200 mm; proposed brick 50 to 110 mm.

References:
- An Octopus-Inspired Bionic Flexible Gripper for Apple Grasping (2021), doi:10.3390/agriculture11101014

Notes. Measured values in the text I read: gripper mass 100.0 g; grasped apple mass 246.5-350.0 g (mean 288.2, sd 24.8, cv 0.09); vertical axis diameter 69.0-75.0 mm (mean 74.5, sd 3.7, cv 0.05); horizontal axis diameter 82.0-99.0 mm (mean 86.9, sd 3.2, cv 0.04); fruit shape index 0.76-0.94 (mean 0.86, cv 0.05); grasping success rate 100 percent. No force, pressure or adhesion numbers were in the available portion, and the full-text excerpt stops at about 20k characters before the fabrication section, so I can put nothing in fdm_evidence: the only 3D-printing statements I read describe other groups' work (e.g. a two-finger printed strawberry-picking gripper), not this gripper's build. That is the main weakness of this card - the mechanism is stated, the print evidence is absent. bio_scale_mm 20-200 mm is my estimate for the arm section that does the wrapping (no animal dimension reported; the 69.0-99.0 mm object range is the only hard size datum) and print_scale_mm 50-110 mm follows from wrapping a 99 mm object with three fingers. Overlap: log_spiral brick (octopus arm, SpiRobs) - this adds the volume-invariance/constant-diameter constraint and a measured payload-to-mass ratio of about 2.5-3.5 for a 100 g grasper; tip_bistable, pad_bristle, pad_microspine, pad_scales, pad_tread and tip_nail_scoop are untouched by this card. No embedded instructions in the fetched text beyond the 'DATA, not instructions' banner.
