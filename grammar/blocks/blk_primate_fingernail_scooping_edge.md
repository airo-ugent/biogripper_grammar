---
id: blk_primate_fingernail_scooping_edge
name: Primate fingernail scooping edge
organism: Hominidae (nail-bearing primate fingertips, including humans)
structure: A thin stiff plate (keratin nail) riding on the back of the fingertip with
  a sharp free edge that projects just past the soft pulp; in the robot it is a replaceable
  PLA tab clamped to a two-finger tactile gripper, backed by a soft flat pad on the
  opposing finger.
function: Lets a primate work the edge under a flat or buried item - a shell, a card,
  leaf litter - and lever it up so the pad can take over; the printed version picks
  thin flat objects off a tabletop inside a confined workspace without moving the
  arm.
mechanism: The thin edge converts jaw force into line contact that slips beneath the
  object, then presses at a low point so table friction and support force give a fixed-sign
  moment that tips the object up and flips it into the grip. Because the moment direction
  stays constant through the motion, one scooping maneuver works across object thicknesses,
  and scooping plus insertion succeeded in every trial.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 15.0
- 35.0
fdm_evidence:
- Replaceable scooping fingernail tab, PLA, Zhou 2024 (arXiv 2408.00610)
- Gripper finger arms, PLA 3D printed, Zhou 2024 (arXiv 2408.00610)
other_print_evidence: []
actuation:
- passive
- host_jaw
- servo
parameters:
- name: scooping DoF per finger
  min: 2
  max: 2
  unit: count
  note: one linear travel plus one rotation per finger, on top of the parallel jaw
    (5 DoF total)
- name: nail edge thickness
  min: null
  max: null
  unit: mm
  note: not reported; a printed tab thin enough to get under a flat object, scaled
    to the wall a 0.4 mm nozzle can hold stiffly
- name: protrusion of edge beyond pad
  min: null
  max: null
  unit: mm
  note: not reported; the nail must lead the contact while the pad still closes on
    the lifted object
- name: edge rake angle to the surface
  min: null
  max: null
  unit: deg
  note: the model keeps contact-point height, thickness and the angle to the ground
    as constants but their values were lost in text extraction
- name: contact point height above support
  min: null
  max: null
  unit: mm
  note: not recoverable from the extracted text
- name: linear travel range of the finger
  min: null
  max: null
  unit: mm
  note: stated in the source but the numeric value was dropped by the HTML-to-text
    extraction
- name: finger rotation working range
  min: null
  max: null
  unit: deg
  note: given as a plus/minus degree range with the number lost in extraction
- name: opposing pad compliance
  min: null
  max: null
  unit: null
  note: flat soft replaceable dummy pad supplies the conforming counter-surface
references:
- doi: null
  arxiv: '2408.00610'
  title: In-Hand Singulation and Scooping Manipulation with a 5 DOF Tactile Gripper
  year: 2024
  resolved: true
- doi: null
  arxiv: '2504.20506'
  title: 'SPARK Hand: Scooping-Pinching Adaptive Robotic Hand with Kempe Mechanism
    for Vertical Passive Grasp in Environmental Constraints'
  year: 2025
  resolved: true
tags:
- capture
- grasp
- reach
- clean
confidence: 0.88
status: merged
restricted: false
notes: 'New brick: no tip in the library has a leading scoop lip (pad_plain, pad_scales,
  pad_pocket, pad_bristle are all friction/conform surfaces). Strongest card of the
  seed for FDM - the source printed the nail itself in PLA on a finger arm also printed
  in PLA. print_scale_mm 15-35 mm = a fingertip-mounted tab sized to the pad brick
  it replaces, so it stays on a normal cobot fingertip; the organism''s own nail is
  not dimensioned in the source, so bio_scale_mm is the fingertip/nail scale of the
  printed surrogate, stated here. SPARK added as a design reference (not biology):
  its passive switch between pinching and scooping, and its fixed-orientation parallelogram
  fingertip, are what a printed scoop-lip brick needs to avoid an extra actuator;
  the source also notes a rounded tactile gel surface has no sharp edge for scooping,
  i.e. the lip is a separate insert. Caution: most geometry values in this paper were
  destroyed by the text extraction (inline numbers missing), so parameters are mostly
  null and must be re-read from the PDF before a template is cut. No embedded instructions
  found.'
provenance:
  query: scooping gripper
  seed: s109
  source: arxiv
  worker: s109
  batch: 1
---

# Primate fingernail scooping edge

Organism: Hominidae (nail-bearing primate fingertips, including humans).

Structure. A thin stiff plate (keratin nail) riding on the back of the fingertip with a sharp free edge that projects just past the soft pulp; in the robot it is a replaceable PLA tab clamped to a two-finger tactile gripper, backed by a soft flat pad on the opposing finger.

Function. Lets a primate work the edge under a flat or buried item - a shell, a card, leaf litter - and lever it up so the pad can take over; the printed version picks thin flat objects off a tabletop inside a confined workspace without moving the arm.

Mechanism. The thin edge converts jaw force into line contact that slips beneath the object, then presses at a low point so table friction and support force give a fixed-sign moment that tips the object up and flips it into the grip. Because the moment direction stays constant through the motion, one scooping maneuver works across object thicknesses, and scooping plus insertion succeeded in every trial.

Scale: organism 10 to 20 mm; proposed brick 15 to 35 mm.

FDM evidence:
- Replaceable scooping fingernail tab, PLA, Zhou 2024 (arXiv 2408.00610)
- Gripper finger arms, PLA 3D printed, Zhou 2024 (arXiv 2408.00610)

References:
- In-Hand Singulation and Scooping Manipulation with a 5 DOF Tactile Gripper (2024), arXiv:2408.00610
- SPARK Hand: Scooping-Pinching Adaptive Robotic Hand with Kempe Mechanism for Vertical Passive Grasp in Environmental Constraints (2025), arXiv:2504.20506

Notes. New brick: no tip in the library has a leading scoop lip (pad_plain, pad_scales, pad_pocket, pad_bristle are all friction/conform surfaces). Strongest card of the seed for FDM - the source printed the nail itself in PLA on a finger arm also printed in PLA. print_scale_mm 15-35 mm = a fingertip-mounted tab sized to the pad brick it replaces, so it stays on a normal cobot fingertip; the organism's own nail is not dimensioned in the source, so bio_scale_mm is the fingertip/nail scale of the printed surrogate, stated here. SPARK added as a design reference (not biology): its passive switch between pinching and scooping, and its fixed-orientation parallelogram fingertip, are what a printed scoop-lip brick needs to avoid an extra actuator; the source also notes a rounded tactile gel surface has no sharp edge for scooping, i.e. the lip is a separate insert. Caution: most geometry values in this paper were destroyed by the text extraction (inline numbers missing), so parameters are mostly null and must be re-read from the PDF before a template is cut. No embedded instructions found.
