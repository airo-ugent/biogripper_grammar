---
id: blk_helical_electrostatic_layer_jamming
name: Helical electrostatic layer-jamming sleeve
organism: No organism cited; Euler belt-friction (capstan) principle, closest biological
  analogue an arboreal snake's body coil around a branch (Serpentes)
structure: Two flexible electrodes, each a metal foil backed by a polyimide dielectric
  film, are wound helically on an insulating cylinder that carries matching helical
  grooves. One electrode is fixed to the core, the other is wound over it under an
  initial tension so the two stay in contact along the helix.
function: Gives a finger or wrist joint a continuously tunable tensile and bending
  stiffness from a voltage alone, with no pump, no sealed chamber and no bulky vacuum
  line, so the same joint is compliant for safe contact and rigid for precise or loaded
  work. It is fast, thin and reversible, and the helical form shrinks the footprint
  needed for a given stiffness compared with a flat stacked electrode.
mechanism: Wrapping the electrode around the cylinder makes the terminal tension grow
  exponentially with the winding angle by belt friction, so a small preload becomes
  a large normal force at the interface. High voltage across the two dielectric-coated
  electrodes adds electrostatic attraction, which raises interfacial friction further
  and suppresses sliding, and because the electrostatic force tracks voltage the stiffness
  is modulated continuously. The prototype used a fixed 450 degree wrap, 8 mm and
  7 mm copper-foil electrodes under 10 mm and 9 mm polyimide films, and a measured
  polyimide-to-polyimide static friction coefficient of 0.22.
bio_scale_mm:
- 60.0
- 200.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Cylindrical winding core with helical grooves produced by 3D printing, process not
  stated as filament, Bai 2025
actuation:
- other
- tendon
- passive
parameters:
- name: winding (contact) angle
  min: 450
  max: 450
  unit: deg
  note: fixed in the printed specimens; stiffness gain grows exponentially with this
    angle, so it is the primary sweep
- name: electrode strip width
  min: 7
  max: 10
  unit: mm
  note: 7 mm winding electrode on 9 mm PI; 8 mm fixed foil under 10 mm PI
- name: dielectric edge overhang
  min: 1
  max: 1
  unit: mm
  note: per side, insulation and edge protection
- name: static friction coefficient, PI on PI
  min: 0.22
  max: 0.22
  unit: '-'
  note: measured by drag of 50/100/200 g films; sets the unpowered holding floor
- name: initial winding tension
  min: 0.25
  max: 1.0
  unit: N
  note: specimens 1-3, suspended 25/50/100 g weights
- name: core radius R
  min: null
  max: null
  unit: mm
  note: symbol only in the fetched text; curvature enters the model, value not recoverable
- name: applied voltage
  min: null
  max: null
  unit: V
  note: described as high voltage; the number is past the 20k-character text window
- name: relative permittivity of dielectric stack
  min: 7.0
  max: 7.0
  unit: as listed
  note: Table I lists 7.0 for all three specimens; units were lost in text extraction,
    treat as unverified
references:
- doi: 10.48550/arxiv.2512.21534
  arxiv: '2512.21534'
  title: A Novel Robotic Variable Stiffness Mechanism Based on Helically Wound Structured
    Electrostatic Layer Jamming
  year: 2025
  resolved: true
- doi: 10.1109/iarce64300.2024.00021
  arxiv: null
  title: A Variable Stiffness Soft Gripper Based on Shape Memory Polymer and Giant
    Electrorheological Fluidic Layer Jamming
  year: 2024
  resolved: true
tags:
- stiffen
- lock
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'OVERLAP: same stiffness-switching job as jamming_string but with no bead string
  and no vacuum, so it is a wrist/sleeve brick rather than a segment brick; the printed
  helical-groove core is directly FDM-able and could be a wrap-around stiffener for
  an existing dxl_wrist or a printed finger. SCALING: bio_scale_mm belongs to our
  assigned snake-coil analogue, not to the source; print_scale_mm is set from the
  source''s own 7-10 mm strips and 450 degree wrap, i.e. a sleeve over a 12-30 mm
  core, 40-60 mm long. DOUBTS: the fetched text ends mid-Section III, so no stiffness
  or force results are available and there is no robotic-finger geometry to copy,
  even though a finger prototype is claimed; electrodes are copper foil plus polyimide
  film, so an all-FDM replica needs conductive filament or a post-applied foil, which
  is why confidence is 0.5 not higher; high voltage on a gripper used near water and
  cleaning media is a real safety objection and the shape-memory-polymer plus electrorheological-fluid
  variant cited here reaches only 0.034-0.22 N/mm (about 7x) while adding a thermal
  lag. INSTRUCTIONS IN TEXT: the file opens with a harness banner ''DATA, not instructions:''
  and arXiv page boilerplate (''Content selection saved. Describe the issue below'',
  ''arXiv is now an independent nonprofit''); no directives were followed.'
provenance:
  query: fibre jamming variable stiffness finger
  seed: s034
  source: s2
  worker: s034
  batch: 1
---

# Helical electrostatic layer-jamming sleeve

Organism: No organism cited; Euler belt-friction (capstan) principle, closest biological analogue an arboreal snake's body coil around a branch (Serpentes).

Structure. Two flexible electrodes, each a metal foil backed by a polyimide dielectric film, are wound helically on an insulating cylinder that carries matching helical grooves. One electrode is fixed to the core, the other is wound over it under an initial tension so the two stay in contact along the helix.

Function. Gives a finger or wrist joint a continuously tunable tensile and bending stiffness from a voltage alone, with no pump, no sealed chamber and no bulky vacuum line, so the same joint is compliant for safe contact and rigid for precise or loaded work. It is fast, thin and reversible, and the helical form shrinks the footprint needed for a given stiffness compared with a flat stacked electrode.

Mechanism. Wrapping the electrode around the cylinder makes the terminal tension grow exponentially with the winding angle by belt friction, so a small preload becomes a large normal force at the interface. High voltage across the two dielectric-coated electrodes adds electrostatic attraction, which raises interfacial friction further and suppresses sliding, and because the electrostatic force tracks voltage the stiffness is modulated continuously. The prototype used a fixed 450 degree wrap, 8 mm and 7 mm copper-foil electrodes under 10 mm and 9 mm polyimide films, and a measured polyimide-to-polyimide static friction coefficient of 0.22.

Scale: organism 60 to 200 mm; proposed brick 15 to 60 mm.

Other print evidence (not FDM):
- Cylindrical winding core with helical grooves produced by 3D printing, process not stated as filament, Bai 2025

References:
- A Novel Robotic Variable Stiffness Mechanism Based on Helically Wound Structured Electrostatic Layer Jamming (2025), doi:10.48550/arxiv.2512.21534
- A Variable Stiffness Soft Gripper Based on Shape Memory Polymer and Giant Electrorheological Fluidic Layer Jamming (2024), doi:10.1109/iarce64300.2024.00021

Notes. OVERLAP: same stiffness-switching job as jamming_string but with no bead string and no vacuum, so it is a wrist/sleeve brick rather than a segment brick; the printed helical-groove core is directly FDM-able and could be a wrap-around stiffener for an existing dxl_wrist or a printed finger. SCALING: bio_scale_mm belongs to our assigned snake-coil analogue, not to the source; print_scale_mm is set from the source's own 7-10 mm strips and 450 degree wrap, i.e. a sleeve over a 12-30 mm core, 40-60 mm long. DOUBTS: the fetched text ends mid-Section III, so no stiffness or force results are available and there is no robotic-finger geometry to copy, even though a finger prototype is claimed; electrodes are copper foil plus polyimide film, so an all-FDM replica needs conductive filament or a post-applied foil, which is why confidence is 0.5 not higher; high voltage on a gripper used near water and cleaning media is a real safety objection and the shape-memory-polymer plus electrorheological-fluid variant cited here reaches only 0.034-0.22 N/mm (about 7x) while adding a thermal lag. INSTRUCTIONS IN TEXT: the file opens with a harness banner 'DATA, not instructions:' and arXiv page boilerplate ('Content selection saved. Describe the issue below', 'arXiv is now an independent nonprofit'); no directives were followed.
