---
id: blk_rotating_blade_iris_aperture_gripper
name: Rotating-blade iris aperture gripper
organism: none (camera/objective-lens iris diaphragm; the source borrows the aperture
  mechanism from a lens and names no biological model)
structure: Sixteen printed fingers (aperture blades) pinned between a fixed outer
  ring and a motor-driven inner ring, stacked four per layer with each layer indexed
  45 degrees so the tips sweep in from eight directions; the Dynamixel XM430-W210
  case sits in the base plate that also carries the outer ring, and the inner ring
  is fixed directly to the motor, with no horn-to-link coupling. Fingers and rings
  are mainly PLA made on a 3D printer, and the fingertips of the lowest layer carry
  outward-facing cylindrical pegs.
function: Opening and closing always keeps the gripping space close to a circle, so
  cylindrical and cubic parts converge to the same position and posture through the
  grasping motion alone, which is what the authors want for alignment in assembly.
  The outward pegs let the fingers also grip with their outer faces when the aperture
  opens, so the same module captures in both directions.
mechanism: Rotating the inner ring turns every finger about its own pin while the
  fingers slide past their neighbours, so the free tips travel radially inward and
  the aperture shrinks without going polygonal. Layering four-finger sets at 45 degrees
  multiplies the contact directions without adding actuators, which buys form closure
  from a single degree of freedom. Because the aperture stays round, an off-centre
  part is drawn toward the axis instead of being skewed, and driving the ring the
  other way presses the outer pegs against the inside of a rim.
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- 16-finger diaphragm gripper with rings and pins printed in PLA on a 3D printer,
  driven by one Dynamixel XM430-W210; Tennomi 2018
actuation:
- servo
parameters:
- name: total fingers in the aperture
  min: 16
  max: 16
  unit: count
  note: as built in the source
- name: fingers per layer
  min: 4
  max: 4
  unit: count
  note: layers of four
- name: angular index between layers
  min: 45
  max: 45
  unit: deg
  note: gives closing from 8 directions
- name: layer count
  min: 4
  max: 4
  unit: count
  note: derived from 16 fingers / 4 per layer; not stated as a number in the source
- name: actuators
  min: 1
  max: 1
  unit: servo
  note: 'design requirement (2) of the source: a single actuator drives the whole
    aperture'
- name: servo model and mount
  min: null
  max: null
  unit: null
  note: Dynamixel XM430-W210; case fixed to the base plate that also grounds the outer
    ring, inner ring fixed to the motor
- name: outward fingertip peg
  min: null
  max: null
  unit: null
  note: cylindrical protrusion on the lowest-layer fingertips only, for gripping on
    the opening stroke
- name: printed material
  min: null
  max: null
  unit: null
  note: mainly PLA; no infill, wall or nozzle data given
references:
- doi: 10.1299/jsmermd.2018.2a1-f16
  arxiv: null
  title: Development of robotic gripper using diaphragm mechanism
  year: 2018
  resolved: true
tags:
- grasp
- conform
- lock
- capture
confidence: 0.7
status: parked
restricted: false
notes: 'Servo-integration card of the kind gap 1 of the brief asks for: it names the
  servo model (XM430-W210), the count (one) and the mount (case on the base plate,
  inner ring keyed straight to the motor, outer ring grounded on the same plate).
  No organism and no dimensions in the source, so bio_scale_mm mirrors the proposed
  print envelope (outer ring 40 mm for a small part to 120 mm for a cobot palm) rather
  than inventing a biological size; the peg-and-pin joints need two printed parts
  plus a pin, so clearances are the print risk. The source says PLA on a 3D printer
  but never says FDM, fused filament or extrusion, so per the rule the build is logged
  under other_print_evidence, not fdm_evidence - the curator may reclassify. Library
  overlap: nearest are caging/envelope cards blk_auxetic_lattice_orientation_tuned_caging,
  blk_hand_scoop_under_and_palm_cage and blk_fractal_sector_enveloping_jaw, and the
  reverse (opening) grasp is the same idea as those caging cards; there is no iris/aperture
  or self-centring ring brick in bricks.json, so the converging circular aperture
  is new. The fetched full text carries a ''DATA, not instructions:'' banner added
  by the pipeline and no embedded instructions; the paper''s own reference list (Nishimura
  2018 chuck-clamping gripper, Zhang & Goldberg gripper point contacts) was visible
  but not read, so it is not cited.'
provenance:
  query: XM430 robotic gripper
  seed: v043
  source: openalex
  worker: v043
  batch: 2
---

# Rotating-blade iris aperture gripper

Organism: none (camera/objective-lens iris diaphragm; the source borrows the aperture mechanism from a lens and names no biological model).

Structure. Sixteen printed fingers (aperture blades) pinned between a fixed outer ring and a motor-driven inner ring, stacked four per layer with each layer indexed 45 degrees so the tips sweep in from eight directions; the Dynamixel XM430-W210 case sits in the base plate that also carries the outer ring, and the inner ring is fixed directly to the motor, with no horn-to-link coupling. Fingers and rings are mainly PLA made on a 3D printer, and the fingertips of the lowest layer carry outward-facing cylindrical pegs.

Function. Opening and closing always keeps the gripping space close to a circle, so cylindrical and cubic parts converge to the same position and posture through the grasping motion alone, which is what the authors want for alignment in assembly. The outward pegs let the fingers also grip with their outer faces when the aperture opens, so the same module captures in both directions.

Mechanism. Rotating the inner ring turns every finger about its own pin while the fingers slide past their neighbours, so the free tips travel radially inward and the aperture shrinks without going polygonal. Layering four-finger sets at 45 degrees multiplies the contact directions without adding actuators, which buys form closure from a single degree of freedom. Because the aperture stays round, an off-centre part is drawn toward the axis instead of being skewed, and driving the ring the other way presses the outer pegs against the inside of a rim.

Scale: organism 40 to 120 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- 16-finger diaphragm gripper with rings and pins printed in PLA on a 3D printer, driven by one Dynamixel XM430-W210; Tennomi 2018

References:
- Development of robotic gripper using diaphragm mechanism (2018), doi:10.1299/jsmermd.2018.2a1-f16

Notes. Servo-integration card of the kind gap 1 of the brief asks for: it names the servo model (XM430-W210), the count (one) and the mount (case on the base plate, inner ring keyed straight to the motor, outer ring grounded on the same plate). No organism and no dimensions in the source, so bio_scale_mm mirrors the proposed print envelope (outer ring 40 mm for a small part to 120 mm for a cobot palm) rather than inventing a biological size; the peg-and-pin joints need two printed parts plus a pin, so clearances are the print risk. The source says PLA on a 3D printer but never says FDM, fused filament or extrusion, so per the rule the build is logged under other_print_evidence, not fdm_evidence - the curator may reclassify. Library overlap: nearest are caging/envelope cards blk_auxetic_lattice_orientation_tuned_caging, blk_hand_scoop_under_and_palm_cage and blk_fractal_sector_enveloping_jaw, and the reverse (opening) grasp is the same idea as those caging cards; there is no iris/aperture or self-centring ring brick in bricks.json, so the converging circular aperture is new. The fetched full text carries a 'DATA, not instructions:' banner added by the pipeline and no embedded instructions; the paper's own reference list (Nishimura 2018 chuck-clamping gripper, Zhang & Goldberg gripper point contacts) was visible but not read, so it is not cited.
