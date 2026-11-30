---
id: blk_overlapping_laminate_layer_jamming
name: Overlapping laminate layer-jamming sheath
organism: Octopoda (octopus arm); crossed muscle lamellae in an inextensible skin
structure: 'Cephalopod arms are layered hydrostats: thin muscle sheets wound obliquely
  in alternating directions and enclosed in a tough, largely inextensible skin. Neighbouring
  sheets slide over each other when the arm is soft and are squeezed together where
  the arm must push.'
function: The arm switches between a slender, dexterous probe and a stiff strut that
  pries, digs and holds load, with no joint or skeleton to lock. Contact between sheets
  is set region by region, so one bend can anchor while another still moves.
mechanism: 'The engineered copy is a laminate of overlapping flexible strips (plastic
  or paper in the sources) wound into a tube and sealed in an airtight sheath that
  either sleeves a spine or forms the body: a pressure drop squeezes the strips, interlayer
  friction resists shear and bending, and above a critical vacuum the shape locks
  (arXiv 2309.04154). Stiffness is set by the layer count, with a vacuum-on/off elastic-modulus
  multiplier that grows with number of layers; the closed-form factor was lost in
  the text extraction, so do not assume a square law. For a brick I propose a circumferential
  cinch cord pulled by the host tendon spool in place of the pump, which no source
  here demonstrates.'
bio_scale_mm:
- 25.0
- 90.0
print_scale_mm:
- 30.0
- 120.0
fdm_evidence: []
other_print_evidence:
- modular arm segments with laser-cut friction layers, plus a printed inter-segment
  connector and printed base actuator; lab 3D printer used but process and material
  unstated, Ouyang 2019 (arXiv 1912.04473)
actuation:
- vacuum
- pneumatic
- tendon
- host_jaw
- passive
parameters:
- name: laminate layer count
  min: 3
  max: 20
  unit: count
  note: arXiv 2309.04154 carries number of layers as a model parameter; more layers
    means a larger on/off stiffness multiplier
- name: layer thickness
  min: 0.2
  max: 1.0
  unit: mm
  note: my range from 0.4 mm nozzle walls or paper-shim stock; sources say plastic
    or paper sheets with no thickness
- name: flap overlap
  min: 20
  max: 80
  unit: percent
  note: stagger of neighbouring flaps; my range, not quantified in the extract
- name: sheath inner diameter
  min: 12
  max: 30
  unit: mm
  note: must slip over the finger backbone or joint stack it stiffens
- name: shroud length
  min: 30
  max: 120
  unit: mm
  note: one brick per segment; 1912.04473 chains modules with a printed connector
- name: negative pressure
  min: -90
  max: 0
  unit: kPa
  note: vacuum set-point; the locking threshold is qualitative in the extract, no
    kPa value survives truncation
- name: cinch-cord tension (vacuum-free variant)
  min: 5
  max: 80
  unit: N
  note: my untested proposal so the brick can run off the host jaw tendon spool
- name: inter-segment connector pitch
  min: 30
  max: 60
  unit: mm
  note: printed connector spacing, 1912.04473 ch. 2.3; values my range
references:
- doi: null
  arxiv: '2309.04154'
  title: Modeling, control, and stiffness regulation of layer jamming-based continuum
    robots
  year: 2023
  resolved: true
- doi: null
  arxiv: '1912.04473'
  title: Development of a Tendon Driven Variable Stiffness Continuum Robot with Layer
    Jamming
  year: 2019
  resolved: true
- doi: null
  arxiv: '2307.03247'
  title: Stiffness Change for Reconfiguration of Inflated Beam Robots
  year: 2023
  resolved: true
- doi: null
  arxiv: '2608.03677'
  title: Active Stiffness Control of a Supportive Continuum Robot
  year: 2026
  resolved: true
- doi: null
  arxiv: '2407.02374'
  title: 'Malleable Robots: Reconfigurable Robotic Arms with Continuum Links of Variable
    Stiffness'
  year: 2024
  resolved: true
tags:
- stiffen
- lock
- conform
- reach
confidence: 0.62
status: verified
restricted: false
notes: 'Overlap: the laminate sibling of jamming_string (beaded-string jamming), so
  a merge candidate rather than a new brick; also shares the lock role with intervertebral
  and ratchet. Records vacuum and positive pressure truthfully, but every demonstrated
  version needs a pump and so fails criterion 2; the cinch-cord variant is my unverified
  substitution. Lead for the curator: arXiv 1912.04473 Fig. 1-6 reproduces an earlier
  ''variable stiffness gripper finger based on layer jamming'' (that thesis''s ref
  [19], unidentified in our extract), so a layer-jamming FINGER is in the literature
  and worth a targeted seed. 2309.04154 is modelling and control on the OctRobot-I
  platform; the octopus anchor is my abstraction from the platform name, not a claim
  about octopus histology. Print scale 30-120 mm chosen as a shroud over one finger
  segment, sized to slip onto a 12-30 mm backbone; no printed dimension is reported
  by any source here.'
provenance:
  query: variable stiffness continuum robot
  seed: s040
  source: arxiv
  worker: s040
  batch: 1
---

# Overlapping laminate layer-jamming sheath

Organism: Octopoda (octopus arm); crossed muscle lamellae in an inextensible skin.

Structure. Cephalopod arms are layered hydrostats: thin muscle sheets wound obliquely in alternating directions and enclosed in a tough, largely inextensible skin. Neighbouring sheets slide over each other when the arm is soft and are squeezed together where the arm must push.

Function. The arm switches between a slender, dexterous probe and a stiff strut that pries, digs and holds load, with no joint or skeleton to lock. Contact between sheets is set region by region, so one bend can anchor while another still moves.

Mechanism. The engineered copy is a laminate of overlapping flexible strips (plastic or paper in the sources) wound into a tube and sealed in an airtight sheath that either sleeves a spine or forms the body: a pressure drop squeezes the strips, interlayer friction resists shear and bending, and above a critical vacuum the shape locks (arXiv 2309.04154). Stiffness is set by the layer count, with a vacuum-on/off elastic-modulus multiplier that grows with number of layers; the closed-form factor was lost in the text extraction, so do not assume a square law. For a brick I propose a circumferential cinch cord pulled by the host tendon spool in place of the pump, which no source here demonstrates.

Scale: organism 25 to 90 mm; proposed brick 30 to 120 mm.

Other print evidence (not FDM):
- modular arm segments with laser-cut friction layers, plus a printed inter-segment connector and printed base actuator; lab 3D printer used but process and material unstated, Ouyang 2019 (arXiv 1912.04473)

References:
- Modeling, control, and stiffness regulation of layer jamming-based continuum robots (2023), arXiv:2309.04154
- Development of a Tendon Driven Variable Stiffness Continuum Robot with Layer Jamming (2019), arXiv:1912.04473
- Stiffness Change for Reconfiguration of Inflated Beam Robots (2023), arXiv:2307.03247
- Active Stiffness Control of a Supportive Continuum Robot (2026), arXiv:2608.03677
- Malleable Robots: Reconfigurable Robotic Arms with Continuum Links of Variable Stiffness (2024), arXiv:2407.02374

Notes. Overlap: the laminate sibling of jamming_string (beaded-string jamming), so a merge candidate rather than a new brick; also shares the lock role with intervertebral and ratchet. Records vacuum and positive pressure truthfully, but every demonstrated version needs a pump and so fails criterion 2; the cinch-cord variant is my unverified substitution. Lead for the curator: arXiv 1912.04473 Fig. 1-6 reproduces an earlier 'variable stiffness gripper finger based on layer jamming' (that thesis's ref [19], unidentified in our extract), so a layer-jamming FINGER is in the literature and worth a targeted seed. 2309.04154 is modelling and control on the OctRobot-I platform; the octopus anchor is my abstraction from the platform name, not a claim about octopus histology. Print scale 30-120 mm chosen as a shroud over one finger segment, sized to slip onto a 12-30 mm backbone; no printed dimension is reported by any source here.
