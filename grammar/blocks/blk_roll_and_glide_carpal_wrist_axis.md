---
id: blk_roll_and_glide_carpal_wrist_axis
name: Roll-and-glide carpal wrist axis
organism: Homo sapiens (human radiocarpal and midcarpal joints)
structure: 'The wrist is a two-joint stack: radiocarpal between radius and proximal
  carpals, midcarpal between proximal and distal carpals, with the scaphoid and lunate
  rolling and gliding as the hand swings side to side about an axis through the capitate.
  Liu 2021 sizes a single actuator unit to each of the two joints, so the pair of
  carpal axes sits within roughly one module height of each other.'
function: It delivers two coupled rotations, flexion/extension and ulnar/radial deviation,
  from a very short load-bearing span, and it keeps the hand pointed at the task through
  a curved sweep. The joint does this with a rotation axis that translates instead
  of staying pinned, so the loaded path stays smooth rather than binding.
mechanism: Flexion is shared 60% midcarpal and 40% radiocarpal; extension is shared
  the other way, 66.5% radiocarpal and 33.5% midcarpal, so no single hinge carries
  the whole angle. During ulnar deviation the scaphoid and lunate roll toward the
  ulna while gliding toward the radius, and the roll and glide reverse in radial deviation,
  so the effective axis moves laterally as the joint moves. A brick copied from this
  splits its bend across two stacked hinge axes and lets the deviation axis ride in
  a lateral slot instead of fixing it to a pin, which is what Xu 2021's self-aligning
  mechanism has to do to avoid parasitic torque when a human wrist drives a robot
  joint.
bio_scale_mm:
- 20.0
- 45.0
print_scale_mm:
- 45.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- tendon
- servo
parameters:
- name: flexion angle
  min: 5
  max: 90
  unit: deg
  note: functional 5 deg quoted in Liu 2021 from Palmer 1985; anatomical 0-90 deg
    in Mehrez 2025 Table 2
- name: extension angle
  min: 30
  max: 70
  unit: deg
  note: functional 30 deg (Liu 2021) to anatomical 70 deg (Mehrez 2025)
- name: radial deviation angle
  min: 10
  max: 20
  unit: deg
  note: functional (Liu) / anatomical (Mehrez)
- name: ulnar deviation angle
  min: 15
  max: 50
  unit: deg
  note: functional (Liu) / anatomical (Mehrez)
- name: distal hinge share of flexion
  min: 60
  max: 60
  unit: '%'
  note: midcarpal takes 60%, radiocarpal 40% (Liu 2021); set the two printed hinge
    thicknesses to that ratio for the closing direction
- name: proximal hinge share of extension
  min: 66.5
  max: 66.5
  unit: '%'
  note: radiocarpal takes 66.5% in extension, i.e. the split flips sign between the
    two directions (Liu 2021)
- name: lateral axis float travel
  min: 0
  max: 1.34
  unit: mm
  note: Xu 2021 reports standard error of measurement of axis-misalignment linear
    range of motion below 1.34 mm; that is a noise floor, so treat it as the minimum
    useful slop in a printed float slot
- name: hinge axis spacing along the limb
  min: 20
  max: 45
  unit: mm
  note: no anthropometric figure in these sources; inferred from Liu's 42 mm module
    spanning both carpal joints and Mehrez's 10-22 mm joint bores
references:
- doi: 10.3389/frobt.2021.614623
  arxiv: null
  title: A Compact Soft Robotic Wrist Brace With Origami Actuators
  year: 2021
  resolved: true
- doi: 10.1109/rcar52367.2021.9517487
  arxiv: null
  title: Robot-Assisted quantitative assessment of axis misalignment of wrist joint
  year: 2021
  resolved: true
- doi: 10.1007/s11044-025-10066-0
  arxiv: null
  title: 'Development of an exoskeleton for wrist-joint rehabilitation: modeling,
    identification, and control'
  year: 2025
  resolved: true
tags:
- conform
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'Overlaps registry bricks flexure (plain compliant hinge, no biology) and wrist
  / dxl_wrist (seahorse-tail base): this adds the two-carpal angle split and the translating
  deviation axis, neither of which those carry, so it reads as a merge candidate for
  the wrist family rather than a new family. No printed version of this carpal geometry
  exists in the seed set and other_print_evidence is deliberately empty: the promotion
  case is the mechanical argument (two stacked hinge axes plus a slotted floating
  pivot prints directly in PETG with the pad kept flush on a concave target). bio_scale_mm
  is an inference, not an anthropometric measurement: the sources report device-side
  proxies (Liu''s 42 mm module height covers both carpal joints; Mehrez sizes joint
  bores at 10-22 mm), so treat 20-45 mm as an estimate. The functional range numbers
  (5/30/10/15 deg) are Palmer 1985 as quoted inside Liu 2021; I did not see that source
  itself. Xu 2021''s abstract gives only reliability statistics (ICC(2,1) above 0.866,
  SEM below 1.34 mm), not the mean axis misalignment of the 10 subjects, so the float-travel
  parameter is bounded by noise, not by anatomy.'
provenance:
  query: origami wrist joint robot
  seed: s150
  source: s2
  worker: s150
  batch: 1
---

# Roll-and-glide carpal wrist axis

Organism: Homo sapiens (human radiocarpal and midcarpal joints).

Structure. The wrist is a two-joint stack: radiocarpal between radius and proximal carpals, midcarpal between proximal and distal carpals, with the scaphoid and lunate rolling and gliding as the hand swings side to side about an axis through the capitate. Liu 2021 sizes a single actuator unit to each of the two joints, so the pair of carpal axes sits within roughly one module height of each other.

Function. It delivers two coupled rotations, flexion/extension and ulnar/radial deviation, from a very short load-bearing span, and it keeps the hand pointed at the task through a curved sweep. The joint does this with a rotation axis that translates instead of staying pinned, so the loaded path stays smooth rather than binding.

Mechanism. Flexion is shared 60% midcarpal and 40% radiocarpal; extension is shared the other way, 66.5% radiocarpal and 33.5% midcarpal, so no single hinge carries the whole angle. During ulnar deviation the scaphoid and lunate roll toward the ulna while gliding toward the radius, and the roll and glide reverse in radial deviation, so the effective axis moves laterally as the joint moves. A brick copied from this splits its bend across two stacked hinge axes and lets the deviation axis ride in a lateral slot instead of fixing it to a pin, which is what Xu 2021's self-aligning mechanism has to do to avoid parasitic torque when a human wrist drives a robot joint.

Scale: organism 20 to 45 mm; proposed brick 45 to 80 mm.

References:
- A Compact Soft Robotic Wrist Brace With Origami Actuators (2021), doi:10.3389/frobt.2021.614623
- Robot-Assisted quantitative assessment of axis misalignment of wrist joint (2021), doi:10.1109/rcar52367.2021.9517487
- Development of an exoskeleton for wrist-joint rehabilitation: modeling, identification, and control (2025), doi:10.1007/s11044-025-10066-0

Notes. Overlaps registry bricks flexure (plain compliant hinge, no biology) and wrist / dxl_wrist (seahorse-tail base): this adds the two-carpal angle split and the translating deviation axis, neither of which those carry, so it reads as a merge candidate for the wrist family rather than a new family. No printed version of this carpal geometry exists in the seed set and other_print_evidence is deliberately empty: the promotion case is the mechanical argument (two stacked hinge axes plus a slotted floating pivot prints directly in PETG with the pad kept flush on a concave target). bio_scale_mm is an inference, not an anthropometric measurement: the sources report device-side proxies (Liu's 42 mm module height covers both carpal joints; Mehrez sizes joint bores at 10-22 mm), so treat 20-45 mm as an estimate. The functional range numbers (5/30/10/15 deg) are Palmer 1985 as quoted inside Liu 2021; I did not see that source itself. Xu 2021's abstract gives only reliability statistics (ICC(2,1) above 0.866, SEM below 1.34 mm), not the mean axis misalignment of the 10 subjects, so the float-travel parameter is bounded by noise, not by anatomy.
