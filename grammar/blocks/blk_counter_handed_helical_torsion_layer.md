---
id: blk_counter_handed_helical_torsion_layer
name: Counter-handed helical torsion layer
organism: Octopus rubescens arm (with O. vulgaris biomechanics)
structure: Three layers of helically wound oblique muscle on each side of the arm,
  with fibre handedness alternating from layer to layer and opposite to the mirror-side
  set, so the similarly-handed layers act as two composite helices, right and left,
  running the whole arm length. Connective tissue at the oral and aboral faces ties
  the two sides into one torque loop.
function: 'Contracting one helical set twists the arm about its own axis, which is
  how an octopus re-aims its sucker-lined face: suckers turned outward to probe a
  gap, or rolled inward to grasp what it found on the far side.'
mechanism: 'Each helix behaves as a wound tendon sheath: shortening along a 74-degree
  helix loads the core in torsion, and the two handednesses oppose each other, so
  direction is chosen by which set fires. The simulation found the winding angle taken
  from tractography to be the one maximising twist output, and found that taper moves
  the optimum. Behaviourally the torsion is near-symmetric (739 clockwise versus 687
  counterclockwise) and rare in the proximal third, so twist is a distal, both-ways
  capability.'
bio_scale_mm:
- 24.0
- 200.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- pneumatic
- passive
parameters:
- name: helical winding angle from the arm axis
  min: 74
  max: 74
  unit: deg
  note: Measured by diffusion-MRI tractography of an O. rubescens arm and found in
    simulation to maximise twist; the most transferable number on this card.
- name: helical strands per handedness
  min: 4
  max: 4
  unit: count
  note: Model uses four right-handed plus four left-handed strands over the full arm
    length.
- name: oblique-muscle share of cross-sectional area
  min: 20
  max: 20
  unit: percent
  note: 'Part of the stated budget: nerve cord 10, longitudinal 50, transverse 20,
    oblique 20.'
- name: oblique layers per side
  min: 3
  max: 3
  unit: count
  note: External, medial, internal; handedness alternates by layer and is opposite
    to the contralateral pair.
- name: shear-pad span across the torque loop
  min: 2.4
  max: 24
  unit: mm
  note: Derived from the 24 mm base diameter and the 10 percent nerve-cord share.
    The connective tissue at the oral and aboral faces closes the load path, so a
    printed version needs top and bottom shear pads rather than a free wrap.
- name: taper angle of the twisted element
  min: 87
  max: 87
  unit: deg
  note: Tekinalp 2023 value for the modelled arm; their sensitivity study shows the
    optimum winding angle moves with taper.
- name: torsion direction balance
  min: 48
  max: 52
  unit: percent clockwise
  note: '739 of 1426 observed torsions clockwise: design both hands equally, do not
    bias one.'
- name: arm regions where torsion is usable
  min: 2
  max: 3
  unit: arm thirds (medial, distal)
  note: Only 15 of 1426 torsions were proximal in arm pair 1, and proximal counterclockwise
    torsion in arm R1 was never recorded across 192 possible region-deformation combinations.
references:
- doi: 10.48550/arxiv.2304.08413
  arxiv: null
  title: Topology, dynamics, and control of an octopus-analog muscular hydrostat
  year: 2023
  resolved: true
- doi: 10.1038/s41598-020-77873-7
  arxiv: null
  title: Octopus arms exhibit exceptional flexibility
  year: 2020
  resolved: true
- doi: 10.3390/biomimetics10120813
  arxiv: null
  title: Design and Sensing Frameworks of Soft Octopus-Inspired Grippers Toward Artificial
    Intelligence
  year: 2025
  resolved: true
tags:
- wrap
- conform
- grasp
- reach
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: an alternative roll axis for the wrist and dxl_wrist bricks, which
  currently take rotation from a dynamixel; this yields roll from the finger''s own
  tendon run, so a wrist brick can be motor-free where only roll is needed. Interacts
  with the route brick (tendon routing) and, if the helix must hold, with ratchet
  or jamming_string. Choi 2025 is a review whose abstract covers tentacle-like actuators
  and arm-curvature control; it corroborates that twist is a live design axis in this
  family but gives no measurement, so no parameter comes from it. Print scale: a 25-60
  mm roll sleeve sitting between finger_root and the first segment; the 74 deg helix
  prints either as two opposed tendon runs over a tube or as a helical extrusion path,
  which is why the sleeve is the brick and not the whole arm. This mechanism is simulated
  and imaged but never built, so output torque is unknown; 0.6 reflects printability,
  not validated performance.'
provenance:
  query: octopus arm bending wrapping kinematics
  seed: s002
  source: openalex
  worker: s002
  batch: 1
---

# Counter-handed helical torsion layer

Organism: Octopus rubescens arm (with O. vulgaris biomechanics).

Structure. Three layers of helically wound oblique muscle on each side of the arm, with fibre handedness alternating from layer to layer and opposite to the mirror-side set, so the similarly-handed layers act as two composite helices, right and left, running the whole arm length. Connective tissue at the oral and aboral faces ties the two sides into one torque loop.

Function. Contracting one helical set twists the arm about its own axis, which is how an octopus re-aims its sucker-lined face: suckers turned outward to probe a gap, or rolled inward to grasp what it found on the far side.

Mechanism. Each helix behaves as a wound tendon sheath: shortening along a 74-degree helix loads the core in torsion, and the two handednesses oppose each other, so direction is chosen by which set fires. The simulation found the winding angle taken from tractography to be the one maximising twist output, and found that taper moves the optimum. Behaviourally the torsion is near-symmetric (739 clockwise versus 687 counterclockwise) and rare in the proximal third, so twist is a distal, both-ways capability.

Scale: organism 24 to 200 mm; proposed brick 25 to 60 mm.

References:
- Topology, dynamics, and control of an octopus-analog muscular hydrostat (2023), doi:10.48550/arxiv.2304.08413
- Octopus arms exhibit exceptional flexibility (2020), doi:10.1038/s41598-020-77873-7
- Design and Sensing Frameworks of Soft Octopus-Inspired Grippers Toward Artificial Intelligence (2025), doi:10.3390/biomimetics10120813

Notes. OVERLAP: an alternative roll axis for the wrist and dxl_wrist bricks, which currently take rotation from a dynamixel; this yields roll from the finger's own tendon run, so a wrist brick can be motor-free where only roll is needed. Interacts with the route brick (tendon routing) and, if the helix must hold, with ratchet or jamming_string. Choi 2025 is a review whose abstract covers tentacle-like actuators and arm-curvature control; it corroborates that twist is a live design axis in this family but gives no measurement, so no parameter comes from it. Print scale: a 25-60 mm roll sleeve sitting between finger_root and the first segment; the 74 deg helix prints either as two opposed tendon runs over a tube or as a helical extrusion path, which is why the sleeve is the brick and not the whole arm. This mechanism is simulated and imaged but never built, so output torque is unknown; 0.6 reflects printability, not validated performance.
