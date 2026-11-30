---
id: blk_semi_peaucellier_five_bar_parallel
name: Semi-Peaucellier five-bar parallel finger
organism: None surveyed (engineered straight-line linkage; the sources claim no biological
  analogue)
structure: 'A topology-reduced Peaucellier chain: the classical collinear nodes D-B-E
  are consolidated into a single ternary link and the joints at B and E become sliders,
  cutting the mechanism to five components, with a tension spring between links l7
  and l8 that stops those sliders drifting downward under gravity. The finger wraps
  it in a double parallelogram (two geometrically identical parallelograms in series)
  for orientation hold, a proximal and a distal phalanx, a compression spring S1 between
  two driving links, and a pair of double-toggle limit blocks.'
function: It carries the fingertip in pure translation at invariant orientation across
  the whole stroke, which the authors pitch for precision work (microscopic assembly,
  delicate material handling) and as a replacement for industrial parallel jaws whose
  arc trajectory forces extra Z teaching. A second mode rotates the secondary phalanx
  so the same finger can conform to large irregular or deformable items such as citrus
  fruit.
mechanism: 'Straight-line motion follows from the Peaucellier invariant: the isosceles
  triangles on the common base C1-C2 keep the product DE x BE constant, so D travels
  on a line orthogonal to AE. A motor drives a worm gear set into active and passive
  gears and an actuation rod, whose arc is converted into linear travel of the distal
  phalanx, with a torsion spring S2 preset at 60 degrees to the base holding the driving
  linkage in static operation. During parallel pinching S1 locks the two driving links
  into one rigid triangle; at the end of the stroke the motor keeps turning, S1 yields,
  the driving links displace relative to each other and the parallelogram deforms,
  pronating the whole finger assembly into the adaptive mode.'
bio_scale_mm:
- 90.0
- 150.0
print_scale_mm:
- 90.0
- 150.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: links in the reduced straight-line chain
  min: 5
  max: 5
  unit: count
  note: classical Peaucellier is 8-bar; the sibling OPL gripper also drops exactly
    two interference-prone links while keeping the straight-line property
- name: component count reduction vs classical Peaucellier
  min: 37.5
  max: 37.5
  unit: '%'
  note: claimed by the SP paper for its topology redesign
- name: Z-axis recalibration reduction vs arc-trajectory grippers
  min: 30
  max: 30
  unit: '%'
  note: claimed in the abstract; the practical payoff of a constant-height fingertip
- name: driving-link torsion spring preset angle
  min: 60
  max: 60
  unit: deg
  note: relative to the base at static operation; the motor closes by reducing this
    spacing until the double-toggle blocks touch
- name: finger normal contact force in the pinch model
  min: 1
  max: 20
  unit: N
  note: range used for the MATLAB maximum-supported-mass simulation (Table I), not
    a measured grip force
- name: finger-object friction coefficient in the model
  min: 0.1
  max: 1.0
  unit: '-'
  note: Table I of the simulation
- name: slider anti-drift tension spring rate
  min: null
  max: null
  unit: N/mm
  note: between links l7 and l8; the paper states gravity drift degrades the line
    without it, but gives no value in the fetched text
- name: maximum supported object mass
  min: null
  max: null
  unit: g
  note: available only as a closed form in mu, Fn, d, alpha and max T (Eq. 8), whose
    numeric plot inputs are above
references:
- doi: 10.1109/case58245.2025.11163785
  arxiv: '2510.16524'
  title: Semi-Peaucellier Linkage and Differential Mechanism for Linear Pinching and
    Self-Adaptive Grasping
  year: 2025
  resolved: true
- doi: 10.1109/icarm65671.2025.11293470
  arxiv: null
  title: 'Peaucellier Gripper: A Novel Underactuated Gripper for Linear Pinching and
    Self-adaptive Grasp with the Peaucellier Linkage'
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
- wipe
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: direct duplicate risk with the existing verified brick blk_peaucellier_straight_line_pinch_joint
  - what this card adds is the reduced 5-bar topology (ternary link + two sliders),
  the gravity-drift failure mode and its spring fix, the 60-degree preset, and the
  37.5% / 30% figures; treat as a merge/parameter update, not a new brick. The two
  references are independent groups arriving at the same 8-bar-to-5-bar reduction
  (Ding/Fan/Zhu/Zhao vs Ding/Chen/Yang/Zhang, both 2025, same first author and same
  sponsor footnotes), so the evidence is not as independent as it looks. PRINT: neither
  text names any print process or material, so both evidence lists are empty - the
  mechanism argument for printability is that it is planar bars with pin and slider
  joints, the same build class as the PLA prototype on the Hoecken card, but the two
  prismatic sliders want a printed rail (PETG or PLA, metal shaft optional) and the
  spring parts want to stay metal or become printed TPU leaves. SCALES: no organism
  and no linear dimension survives in either fetched text (the SP parameter tables
  came through as row labels only), so bio_scale_mm mirrors print_scale_mm as an explicitly
  derived finger-size bracket, not a reported measurement - do not promote these numbers
  as source data. Actuation is one motor with a worm/planetary gear train, no servo
  model named. Lower confidence than card 1 because of the unstated build and the
  slider friction the paper itself reports.'
provenance:
  query: self-adaptive linkage finger parallel grasp servo
  seed: k009
  source: s2
  worker: k009
  batch: 2
---

# Semi-Peaucellier five-bar parallel finger

Organism: None surveyed (engineered straight-line linkage; the sources claim no biological analogue).

Structure. A topology-reduced Peaucellier chain: the classical collinear nodes D-B-E are consolidated into a single ternary link and the joints at B and E become sliders, cutting the mechanism to five components, with a tension spring between links l7 and l8 that stops those sliders drifting downward under gravity. The finger wraps it in a double parallelogram (two geometrically identical parallelograms in series) for orientation hold, a proximal and a distal phalanx, a compression spring S1 between two driving links, and a pair of double-toggle limit blocks.

Function. It carries the fingertip in pure translation at invariant orientation across the whole stroke, which the authors pitch for precision work (microscopic assembly, delicate material handling) and as a replacement for industrial parallel jaws whose arc trajectory forces extra Z teaching. A second mode rotates the secondary phalanx so the same finger can conform to large irregular or deformable items such as citrus fruit.

Mechanism. Straight-line motion follows from the Peaucellier invariant: the isosceles triangles on the common base C1-C2 keep the product DE x BE constant, so D travels on a line orthogonal to AE. A motor drives a worm gear set into active and passive gears and an actuation rod, whose arc is converted into linear travel of the distal phalanx, with a torsion spring S2 preset at 60 degrees to the base holding the driving linkage in static operation. During parallel pinching S1 locks the two driving links into one rigid triangle; at the end of the stroke the motor keeps turning, S1 yields, the driving links displace relative to each other and the parallelogram deforms, pronating the whole finger assembly into the adaptive mode.

Scale: organism 90 to 150 mm; proposed brick 90 to 150 mm.

References:
- Semi-Peaucellier Linkage and Differential Mechanism for Linear Pinching and Self-Adaptive Grasping (2025), doi:10.1109/case58245.2025.11163785
- Peaucellier Gripper: A Novel Underactuated Gripper for Linear Pinching and Self-adaptive Grasp with the Peaucellier Linkage (2025), doi:10.1109/icarm65671.2025.11293470

Notes. OVERLAP: direct duplicate risk with the existing verified brick blk_peaucellier_straight_line_pinch_joint - what this card adds is the reduced 5-bar topology (ternary link + two sliders), the gravity-drift failure mode and its spring fix, the 60-degree preset, and the 37.5% / 30% figures; treat as a merge/parameter update, not a new brick. The two references are independent groups arriving at the same 8-bar-to-5-bar reduction (Ding/Fan/Zhu/Zhao vs Ding/Chen/Yang/Zhang, both 2025, same first author and same sponsor footnotes), so the evidence is not as independent as it looks. PRINT: neither text names any print process or material, so both evidence lists are empty - the mechanism argument for printability is that it is planar bars with pin and slider joints, the same build class as the PLA prototype on the Hoecken card, but the two prismatic sliders want a printed rail (PETG or PLA, metal shaft optional) and the spring parts want to stay metal or become printed TPU leaves. SCALES: no organism and no linear dimension survives in either fetched text (the SP parameter tables came through as row labels only), so bio_scale_mm mirrors print_scale_mm as an explicitly derived finger-size bracket, not a reported measurement - do not promote these numbers as source data. Actuation is one motor with a worm/planetary gear train, no servo model named. Lower confidence than card 1 because of the unstated build and the slider friction the paper itself reports.
