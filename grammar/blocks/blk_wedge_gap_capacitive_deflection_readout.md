---
id: blk_wedge_gap_capacitive_deflection_readout
name: Wedge-gap capacitive deflection readout
organism: None - engineered fringing-effect capacitive sensor built into a remote-center
  compliance mount (no organism in this seed)
structure: Three sensing units at 120 degrees on the fixed bottom plate, each a pair
  of triangular-prism electrodes facing a matching grounded prism hung from the moving
  top plate, giving six wedge-shaped gaps; the prisms sit on a PCB whose rectangular
  electrodes feed an on-board capacitance-to-digital converter.
function: It measures the passive deflection of the compliance device in six axes,
  three translations and three rotations, so the controller knows how far the RCC
  has been pushed over and can see jamming or over-travel that a blind passive compensator
  hides.
mechanism: A normal gap change moves both wedges of a unit symmetrically while a shear
  displacement moves them asymmetrically, and the three units at 120 degrees separate
  those patterns into six components. Fringing dominates the capacitance of a millimetre-scale
  gap, so the wedge angle sets the sensitivity. Multiplying the measured deflection
  by the mount's known stiffness recovers six-axis force and torque without a force
  sensor.
bio_scale_mm:
- 32.0
- 80.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: Wedge prism base
  min: 5
  max: 10
  unit: mm
  note: 8 mm; isosceles right-angled triangle (Kim 2021, full text)
- name: Wedge prism height
  min: 3
  max: 8
  unit: mm
  note: 5 mm (Kim 2021)
- name: Electrode footprint
  min: 5
  max: 8
  unit: mm
  note: rectangular electrodes of 5 x 8 mm on the sensing PCB (Kim 2021)
- name: Initial sensing gap
  min: 1
  max: 2
  unit: mm
  note: six gaps of 2 mm; this gap is also the working range of the sensor (Kim 2021)
- name: Number of sensing units
  min: 3
  max: 3
  unit: count
  note: three units of two cells = six capacitance channels, one grounded part shared
- name: Unit spacing around the plate
  min: 120
  max: 120
  unit: deg
  note: three-fold layout, which is also what makes the readout match an isotropic
    three-pad ring
- name: Sensor and device diameter
  min: 32
  max: 80
  unit: mm
  note: sensor 32 mm inside an 80 mm RCC device (Kim 2021)
- name: Compliance-bar inclination
  min: 0
  max: 4
  unit: deg
  note: the bars (commercial HCL-11A) were assembled at 4 degrees between the plates
references:
- doi: 10.1109/access.2021.3066280
  arxiv: null
  title: Displacement Sensor Integrated Into a Remote Center Compliance Device for
    a Robotic Assembly
  year: 2021
  resolved: true
tags:
- conform
- wipe
- clean
- grasp
confidence: 0.45
status: verified
restricted: false
notes: 'Overlap: blk_capacitive_electrodes_behind_a_tpu_wall, blk_embedded_capacitive_snap_through_state,
  blk_seven_point_capacitive_fingertip_pad, blk_self_sensing_monolithic_flexure_finger
  and the Hall-taxel pad_pocket brick all sense through a wall; what is new here is
  that the sense element lives inside the passive compliance mount and reads its six-degree-of-freedom
  deflection, so a wiping tool could hold normal force by watching deflection against
  a calibrated stiffness with no F/T sensor. Nothing was printed in this source -
  aluminium wedges bolted to a PCB - so both evidence lists are empty; an FDM version
  means printed wedge prisms with conductive-filament or foil electrodes holding a
  2 mm gap. Confidence is low-moderate because the gap is the whole calibration: TPU
  permittivity varies with humidity, the compliant mount creeps, and fringing-capacitance
  sensitivity needs the wedge angle held to fractions of a millimetre. The 32/80 mm
  sizes and the 2 mm gap are read from the full text; the commercial HCL-11A compliance
  bars are not printable and would be replaced by the printed shear body of the first
  card.'
provenance:
  query: remote center compliance device
  seed: rt023
  source: s2
  worker: rt023
  batch: 3
---

# Wedge-gap capacitive deflection readout

Organism: None - engineered fringing-effect capacitive sensor built into a remote-center compliance mount (no organism in this seed).

Structure. Three sensing units at 120 degrees on the fixed bottom plate, each a pair of triangular-prism electrodes facing a matching grounded prism hung from the moving top plate, giving six wedge-shaped gaps; the prisms sit on a PCB whose rectangular electrodes feed an on-board capacitance-to-digital converter.

Function. It measures the passive deflection of the compliance device in six axes, three translations and three rotations, so the controller knows how far the RCC has been pushed over and can see jamming or over-travel that a blind passive compensator hides.

Mechanism. A normal gap change moves both wedges of a unit symmetrically while a shear displacement moves them asymmetrically, and the three units at 120 degrees separate those patterns into six components. Fringing dominates the capacitance of a millimetre-scale gap, so the wedge angle sets the sensitivity. Multiplying the measured deflection by the mount's known stiffness recovers six-axis force and torque without a force sensor.

Scale: organism 32 to 80 mm; proposed brick 40 to 90 mm.

References:
- Displacement Sensor Integrated Into a Remote Center Compliance Device for a Robotic Assembly (2021), doi:10.1109/access.2021.3066280

Notes. Overlap: blk_capacitive_electrodes_behind_a_tpu_wall, blk_embedded_capacitive_snap_through_state, blk_seven_point_capacitive_fingertip_pad, blk_self_sensing_monolithic_flexure_finger and the Hall-taxel pad_pocket brick all sense through a wall; what is new here is that the sense element lives inside the passive compliance mount and reads its six-degree-of-freedom deflection, so a wiping tool could hold normal force by watching deflection against a calibrated stiffness with no F/T sensor. Nothing was printed in this source - aluminium wedges bolted to a PCB - so both evidence lists are empty; an FDM version means printed wedge prisms with conductive-filament or foil electrodes holding a 2 mm gap. Confidence is low-moderate because the gap is the whole calibration: TPU permittivity varies with humidity, the compliant mount creeps, and fringing-capacitance sensitivity needs the wedge angle held to fractions of a millimetre. The 32/80 mm sizes and the 2 mm gap are read from the full text; the commercial HCL-11A compliance bars are not printable and would be replaced by the printed shear body of the first card.
