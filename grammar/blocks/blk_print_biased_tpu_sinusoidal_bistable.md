---
id: blk_print_biased_tpu_sinusoidal_bistable
name: Print-biased TPU sinusoidal bistable beam
organism: 'none (bistable metamaterial unit cell: sinusoidal TPU beam spanning a PLA
  frame)'
structure: 'A sinusoidal beam whose two ends are held by a rigid printed frame, repeated
  as a lattice cell. The beams are TPU and the supporting frame PLA, and a cell can
  be printed starting in any of three configurations: collapsed, expanded, or flat
  (modular).'
function: 'Holds two stable shapes and moves between them by a sudden snap-through,
  dissipating energy in large reversible deformation. As a brick it is a self-holding
  snap ribbon: either state stays put with no power, and it delivers a fixed impulse
  once pushed past its threshold.'
mechanism: 'The sinusoidal beam buckles reversibly between the expanded and collapsed
  states, so its force-displacement curve carries a negative-stiffness step whose
  height is set by beam amplitude, thickness and end restraint. Printing the part
  already in one stable state biases the two thresholds: the force to snap back toward
  the printed-in state fell from 6 N to about 3 N. A second and removable bias comes
  from creep, since ageing the structure held in one state favours that direction
  and ageing it in the opposite state reprograms it without reprinting.'
bio_scale_mm:
- 30.0
- 60.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence:
- Bistable sinusoidal beam metamaterial cells, TPU bistable beams with PLA support
  frames, fused filament fabrication, Weaver and Mailen 2025
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: snap-through transition force
  min: 3
  max: 6
  unit: N
  note: about 3 N toward the printed-in state versus 6 N toward the other state; the
    geometric bias halves one threshold and leaves the other, measured quasi-statically
- name: printed-in start state
  min: null
  max: null
  unit: enum
  note: collapsed | expanded | flat (modular), the three configurations compared;
    flat is the modular choice when one ribbon must be set into either state
- name: beam profile
  min: null
  max: null
  unit: '-'
  note: sinusoidal, one period per cell; amplitude, period and beam count are not
    reported in the accessible abstract
- name: cell span
  min: 30
  max: 60
  unit: mm
  note: proposed for a fingertip snap ribbon, not a source value; chosen so the measured
    3-6 N threshold lands in cobot pinch range
- name: ribbon width
  min: 6
  max: 20
  unit: mm
  note: proposed; sets how many parallel sinusoidal beams share the load, so snap
    force scales roughly linearly with width
- name: ageing time in one stable state
  min: null
  max: null
  unit: h
  note: produces the reprogrammable viscoelastic bias; durations and the force shift
    from ageing alone are not in the accessible abstract
references:
- doi: 10.1088/1361-665x/ae2554
  arxiv: null
  title: Geometric and viscoelastic bias in bistable mechanical metamaterials
  year: 2025
  resolved: true
tags:
- lock
- stiffen
- conform
confidence: 0.75
status: merged
restricted: false
notes: 'Overlap: tip_bistable (flytrap snap). Not one of the four excluded snap mechanisms
  (hummingbird-jaw PVC clamp, snap-through spherical rim, sea-anemone pin dome, helical
  origami coil), and it clears the brief''s bar for restating a snap mechanism because
  it adds a printed TPU/PLA build and measured snap forces. Values from the source:
  transition force 6 N reduced to about 3 N when snapping toward the print configuration;
  geometric and viscoelastic biasing identified as the cause of the tension/compression
  mismatch in earlier quasi-static tests of additively manufactured bistable structures;
  a finite-element model with stiffness proportional damping on the TPU beams matched
  the geometric-bias results. Two template levers: print the ribbon in the state you
  want it to return to, and pre-age it under the jaw to reprogram the asymmetry. No
  snap time (ms), no energy barrier, and no absolute geometry (amplitude, period,
  thickness) appear in the accessible abstract, so those parameters are proposed rather
  than measured. bio_scale_mm mirrors print_scale_mm deliberately because organism
  is none and the source reports no specimen size. Residual risk: TPU creep means
  the second threshold drifts with temperature and duty time, so a cleaning cycle
  that alternates states will not hold a fixed force.'
provenance:
  query: fused filament bistable curved beam
  seed: s006
  source: s2
  worker: s006
  batch: 4
---

# Print-biased TPU sinusoidal bistable beam

Organism: none (bistable metamaterial unit cell: sinusoidal TPU beam spanning a PLA frame).

Structure. A sinusoidal beam whose two ends are held by a rigid printed frame, repeated as a lattice cell. The beams are TPU and the supporting frame PLA, and a cell can be printed starting in any of three configurations: collapsed, expanded, or flat (modular).

Function. Holds two stable shapes and moves between them by a sudden snap-through, dissipating energy in large reversible deformation. As a brick it is a self-holding snap ribbon: either state stays put with no power, and it delivers a fixed impulse once pushed past its threshold.

Mechanism. The sinusoidal beam buckles reversibly between the expanded and collapsed states, so its force-displacement curve carries a negative-stiffness step whose height is set by beam amplitude, thickness and end restraint. Printing the part already in one stable state biases the two thresholds: the force to snap back toward the printed-in state fell from 6 N to about 3 N. A second and removable bias comes from creep, since ageing the structure held in one state favours that direction and ageing it in the opposite state reprograms it without reprinting.

Scale: organism 30 to 60 mm; proposed brick 30 to 60 mm.

FDM evidence:
- Bistable sinusoidal beam metamaterial cells, TPU bistable beams with PLA support frames, fused filament fabrication, Weaver and Mailen 2025

References:
- Geometric and viscoelastic bias in bistable mechanical metamaterials (2025), doi:10.1088/1361-665x/ae2554

Notes. Overlap: tip_bistable (flytrap snap). Not one of the four excluded snap mechanisms (hummingbird-jaw PVC clamp, snap-through spherical rim, sea-anemone pin dome, helical origami coil), and it clears the brief's bar for restating a snap mechanism because it adds a printed TPU/PLA build and measured snap forces. Values from the source: transition force 6 N reduced to about 3 N when snapping toward the print configuration; geometric and viscoelastic biasing identified as the cause of the tension/compression mismatch in earlier quasi-static tests of additively manufactured bistable structures; a finite-element model with stiffness proportional damping on the TPU beams matched the geometric-bias results. Two template levers: print the ribbon in the state you want it to return to, and pre-age it under the jaw to reprogram the asymmetry. No snap time (ms), no energy barrier, and no absolute geometry (amplitude, period, thickness) appear in the accessible abstract, so those parameters are proposed rather than measured. bio_scale_mm mirrors print_scale_mm deliberately because organism is none and the source reports no specimen size. Residual risk: TPU creep means the second threshold drifts with temperature and duty time, so a cleaning cycle that alternates states will not hold a fixed force.
