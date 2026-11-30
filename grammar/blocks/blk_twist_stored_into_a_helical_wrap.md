---
id: blk_twist_stored_into_a_helical_wrap
name: Twist stored into a helical wrap
organism: Octopus arms (modelled from O. rubescens imaging and behaviour)
structure: The arm treated as one long slender elastic rod whose centreline carries
  twist, writhe and link, helically wrapped by the oblique muscle sets and backed
  by off-axis longitudinal masses, with its ends effectively held so injected twist
  cannot escape.
function: It coils the arm around a perch, rail or object and then pushes the tip
  out perpendicular to the coil like a telescope, which is the wrap-and-brace move
  a wiping finger needs on a pipe, or the reach-around move past an obstruction.
mechanism: Contracting one oblique set banks twist in the arm; adding longitudinal
  contraction lowers the pitch of the resulting helix, so stored twist converts into
  writhe and a straight arm reconfigures into a helix and then into a planar spiral
  as twist is released. Re-injecting twist while the longitudinal muscle stays contracted
  extends the arm telescopically and perpendicular to the coil. Because two self-crossings
  change link by four, the finished coil is set by how much twist was banked rather
  than by a shaped tool, and the compliant arm working against solid interfaces passively
  corrects imprecise control around objects of different shapes.
bio_scale_mm:
- 24.0
- 200.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- pneumatic
parameters:
- name: helix pitch angle range during the wrap
  min: 0
  max: 90
  unit: deg
  note: 'Tekinalp''s illustration sweeps constant-arc-length helices over this range:
    low pitch is a tight coil, 90 deg is a planar spiral.'
- name: self-crossings in the coiled arm
  min: 2
  max: 2
  unit: count
  note: The coiling sequence crosses itself twice, taking link and writhe down by
    four.
- name: link banked before release (twist storage)
  min: null
  max: null
  unit: turns
  note: Reported qualitatively as injected twist; the sources give topological bookkeeping,
    not a printable torque number.
- name: coil diameter over arm diameter
  min: null
  max: null
  unit: ratio
  note: Not stated in the texts read; must come from the wrap target (a 20-40 mm rail)
    rather than from the animal.
- name: arm length
  min: 200
  max: 200
  unit: mm
  note: Model arm length, matching measured O. rubescens.
- name: arm base diameter
  min: 24
  max: 24
  unit: mm
  note: Same model arm; slenderness about 8 to 1, which is what makes twist storage
    possible.
- name: taper angle
  min: 87
  max: 87
  unit: deg
  note: Taper shifts the optimum winding angle and therefore how much twist can be
    banked.
- name: rods in the assembled model arm
  min: 197
  max: 197
  unit: count
  note: One nerve cord, eight longitudinal, eight oblique, 180 transverse; context
    for how much distributed actuation biology spends on this move.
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
tags:
- wrap
- conform
- grasp
- clean
- reach
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: closest existing brick is log_spiral (blk_log_spiral, octopus arm
  and elephant trunk via SpiRobs) and the taper brick built on the same source. The
  difference is that log_spiral gets its spiral from geometry while this brick gets
  it from twist banked along a straight element, so wrap radius is tunable at run
  time and one brick can stay straight, helical or planar-spiral. Lane Kennedy 2020
  is cited for the behavioural reality (arms coiling against a substrate, three-dimensional
  helical structures during grasping and manipulation) and for torsion being common
  in medial and distal regions. NO PRINT EVIDENCE: purely in-silico plus live video,
  so both evidence lists are empty. Print scale: a 40-90 mm slender element sized
  to coil around a 20-40 mm pipe, chosen from the target rather than from the 200
  mm arm. Main doubt, and the reason this is the lowest confidence in the batch: a
  5-150 mm FDM element must hold torsion without buckling or over-stretching, which
  argues for thin-walled PETG or a tendon-preloaded TPU tube, and no source measured
  the torque required.'
provenance:
  query: octopus arm bending wrapping kinematics
  seed: s002
  source: openalex
  worker: s002
  batch: 1
---

# Twist stored into a helical wrap

Organism: Octopus arms (modelled from O. rubescens imaging and behaviour).

Structure. The arm treated as one long slender elastic rod whose centreline carries twist, writhe and link, helically wrapped by the oblique muscle sets and backed by off-axis longitudinal masses, with its ends effectively held so injected twist cannot escape.

Function. It coils the arm around a perch, rail or object and then pushes the tip out perpendicular to the coil like a telescope, which is the wrap-and-brace move a wiping finger needs on a pipe, or the reach-around move past an obstruction.

Mechanism. Contracting one oblique set banks twist in the arm; adding longitudinal contraction lowers the pitch of the resulting helix, so stored twist converts into writhe and a straight arm reconfigures into a helix and then into a planar spiral as twist is released. Re-injecting twist while the longitudinal muscle stays contracted extends the arm telescopically and perpendicular to the coil. Because two self-crossings change link by four, the finished coil is set by how much twist was banked rather than by a shaped tool, and the compliant arm working against solid interfaces passively corrects imprecise control around objects of different shapes.

Scale: organism 24 to 200 mm; proposed brick 40 to 90 mm.

References:
- Topology, dynamics, and control of an octopus-analog muscular hydrostat (2023), doi:10.48550/arxiv.2304.08413
- Octopus arms exhibit exceptional flexibility (2020), doi:10.1038/s41598-020-77873-7

Notes. OVERLAP: closest existing brick is log_spiral (blk_log_spiral, octopus arm and elephant trunk via SpiRobs) and the taper brick built on the same source. The difference is that log_spiral gets its spiral from geometry while this brick gets it from twist banked along a straight element, so wrap radius is tunable at run time and one brick can stay straight, helical or planar-spiral. Lane Kennedy 2020 is cited for the behavioural reality (arms coiling against a substrate, three-dimensional helical structures during grasping and manipulation) and for torsion being common in medial and distal regions. NO PRINT EVIDENCE: purely in-silico plus live video, so both evidence lists are empty. Print scale: a 40-90 mm slender element sized to coil around a 20-40 mm pipe, chosen from the target rather than from the 200 mm arm. Main doubt, and the reason this is the lowest confidence in the batch: a 5-150 mm FDM element must hold torsion without buckling or over-stretching, which argues for thin-walled PETG or a tendon-preloaded TPU tube, and no source measured the torque required.
