---
id: blk_mushroom_cap_fibrillar_adhesion_pad
name: Mushroom-cap fibrillar adhesion pad
organism: Gekkonidae (gecko), toe-pad setae and spatulae, as the model for an engineered
  mushroom-tip pillar array
structure: A dense field of slender, slightly tilted elastomer pillars each ending
  in a wider flattened cap, backed by a soft bending layer that plays the role of
  the gecko's toe muscles; one version uses a liquid crystal elastomer hinge driven
  at low voltage, another uses air pressure to control the pad's deformation.
function: Gives strong grip on smooth and mildly rough targets without vacuum - the
  tested grippers transported glass balls and plates, sample bottles, steel weights,
  rough acrylic and flexible photo paper - and drops the load on command.
mechanism: 'The cap enlarges true contact and forces detach to start as a crack at
  its edge, so a light preload builds full adhesion, while the tilted high-aspect-ratio
  stem makes the interface asymmetric between pulling along and against the tilt.
  Cycling the driving layer changes the engagement: positive pressure loads the pillars
  into shear and negative pressure lifts them off, giving a roughly twenty-fold adhesion
  change on ground glass, and switching a liquid crystal elastomer between 0 V and
  a few volts reproduces the same on/off by strain rather than air.'
bio_scale_mm:
- 8.0
- 25.0
print_scale_mm:
- 15.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- passive
- host_jaw
- other
parameters:
- name: pillar_diameter_mm
  min: 0.4
  max: 1.2
  unit: mm
  note: coarse FDM analogue only; the sources' mushroom pillars are micro-moulded
    and their true diameters are not in the abstracts
- name: cap_diameter_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: cap-to-stem ratio about 2, my choice for a printable bridged cap; source values
    not stated
- name: pillar_height_mm
  min: 1.0
  max: 3.0
  unit: mm
  note: assumption; high aspect ratio is the design intent but not quantified in the
    abstracts
- name: pillar_pitch_mm
  min: 0.8
  max: 3.0
  unit: mm
  note: coarse analogue of the setal field; matches pad_bristle's 1-3 mm bristle pitch
- name: tilt_angle_deg
  min: 0
  max: 30
  unit: deg
  note: gecko seta shafts sit near 30 deg in the non-adhering state (Biomimetics 2023)
- name: adhesion_switch_ratio
  min: 10
  max: 20
  unit: '-'
  note: adhesive force increased and reduced by roughly 20-fold for a ground glass
    surface, Advanced Materials Interfaces 2019
- name: drive_voltage_v
  min: 0
  max: 6
  unit: V
  note: usually 6 V or below for the electrically active version, Soft Matter 2020
- name: pad_side_mm
  min: 15
  max: 30
  unit: mm
  note: fingertip pad footprint
references:
- doi: 10.1039/d0sm00787k
  arxiv: null
  title: An electrically active gecko-effect soft gripper under a low voltage by mimicking
    gecko's adhesive structures and toe muscles
  year: 2020
  resolved: true
- doi: 10.1002/admi.201900875
  arxiv: null
  title: Gecko-Effect Inspired Soft Gripper with High and Switchable Adhesion for
    Rough Surfaces
  year: 2019
  resolved: true
- doi: 10.1080/15376494.2020.1857482
  arxiv: null
  title: Theoretical modelling of soft robotic gripper with bioinspired fibrillar
    adhesives
  year: 2021
  resolved: true
tags:
- adhere
- grasp
- conform
confidence: 0.3
status: verified
restricted: false
notes: 'Overlap: this is the fibrillar-adhesive twin of pad_bristle; it earns its
  place by carrying the switchable-adhesion numbers rather than a new geometry. Reported
  measurements: about 20-fold adhesion swing on ground glass between positive and
  negative pressure (Advanced Materials Interfaces 2019); reversible switching at
  usually 6 V or below, high adhesion at 0 V with a preload force and low adhesion
  under voltage (Soft Matter 2020); the theoretical study converts interfacial friction
  into a load-controlled, area-dependent friction force that is much larger than Coulomb
  friction, and gives closed-form bending angle and grasping force versus inflation
  pressure for a fibre-reinforced actuator (Mechanics of Advanced Materials Structures
  2021). Confidence is deliberately low at 0.3: a 5-150 mm FDM brick cannot make a
  sub-millimetre mushroom cap in TPU, only a coarse bridged post field, and no source
  in this seed reports any print process, so both evidence lists are empty and the
  moulded/cast origin of these pads is unstated in what I read. print_scale_mm [15,
  30] is a fingertip pad sized to sit over an existing pad_plain or pad_core body.'
provenance:
  query: gecko toe inspired gripper
  seed: c011
  source: s2
  worker: c011
  batch: 4
---

# Mushroom-cap fibrillar adhesion pad

Organism: Gekkonidae (gecko), toe-pad setae and spatulae, as the model for an engineered mushroom-tip pillar array.

Structure. A dense field of slender, slightly tilted elastomer pillars each ending in a wider flattened cap, backed by a soft bending layer that plays the role of the gecko's toe muscles; one version uses a liquid crystal elastomer hinge driven at low voltage, another uses air pressure to control the pad's deformation.

Function. Gives strong grip on smooth and mildly rough targets without vacuum - the tested grippers transported glass balls and plates, sample bottles, steel weights, rough acrylic and flexible photo paper - and drops the load on command.

Mechanism. The cap enlarges true contact and forces detach to start as a crack at its edge, so a light preload builds full adhesion, while the tilted high-aspect-ratio stem makes the interface asymmetric between pulling along and against the tilt. Cycling the driving layer changes the engagement: positive pressure loads the pillars into shear and negative pressure lifts them off, giving a roughly twenty-fold adhesion change on ground glass, and switching a liquid crystal elastomer between 0 V and a few volts reproduces the same on/off by strain rather than air.

Scale: organism 8 to 25 mm; proposed brick 15 to 30 mm.

References:
- An electrically active gecko-effect soft gripper under a low voltage by mimicking gecko's adhesive structures and toe muscles (2020), doi:10.1039/d0sm00787k
- Gecko-Effect Inspired Soft Gripper with High and Switchable Adhesion for Rough Surfaces (2019), doi:10.1002/admi.201900875
- Theoretical modelling of soft robotic gripper with bioinspired fibrillar adhesives (2021), doi:10.1080/15376494.2020.1857482

Notes. Overlap: this is the fibrillar-adhesive twin of pad_bristle; it earns its place by carrying the switchable-adhesion numbers rather than a new geometry. Reported measurements: about 20-fold adhesion swing on ground glass between positive and negative pressure (Advanced Materials Interfaces 2019); reversible switching at usually 6 V or below, high adhesion at 0 V with a preload force and low adhesion under voltage (Soft Matter 2020); the theoretical study converts interfacial friction into a load-controlled, area-dependent friction force that is much larger than Coulomb friction, and gives closed-form bending angle and grasping force versus inflation pressure for a fibre-reinforced actuator (Mechanics of Advanced Materials Structures 2021). Confidence is deliberately low at 0.3: a 5-150 mm FDM brick cannot make a sub-millimetre mushroom cap in TPU, only a coarse bridged post field, and no source in this seed reports any print process, so both evidence lists are empty and the moulded/cast origin of these pads is unstated in what I read. print_scale_mm [15, 30] is a fingertip pad sized to sit over an existing pad_plain or pad_core body.
