---
id: blk_rolling_contact_joint_with_posture
name: Rolling-contact joint with posture-dependent stiffness
organism: Primates (human metacarpophalangeal condylar joint)
structure: Instead of a pinned hinge, the proximal bone presents a convex condyle
  that rolls on a concave distal surface, so the contact point migrates through the
  arc while collateral ligaments and wrapping tendons run over it. Gilday and colleagues
  build exactly this as non-linear rolling joints in an open parametric hand.
function: Gives a wide arc of motion with a smoothly varying resistance, and lets
  posture itself change how stiff the joint is, with no extra actuator, linkage or
  material switch.
mechanism: 'As the contact point moves, the effective moment arm of every tendon and
  ligament crossing the joint changes with angle, so the same pull yields a different
  torque and the passive resistance is a function of configuration. Measured on the
  printed design the effect is large: variable stiffness over two orders of magnitude
  from one passive structure, with the same low-degree-of-freedom modulating actuation
  across morphologies.'
bio_scale_mm:
- 20.0
- 35.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Open parametric hand produced as single-piece 3D prints in three morphologies (human,
  mirrored human with two thumbs, aye-aye), process and material not stated in the
  abstract, Gilday 2024
actuation:
- tendon
- passive
parameters:
- name: stiffness swing over the posture range
  min: 1
  max: 100
  unit: ratio
  note: '''variable stiffness over two orders of magnitude'' from a passive single-piece
    structure, Gilday 2024'
- name: rolling condyle radius
  min: null
  max: null
  unit: mm
  note: not given in the abstract; it is the design knob that moves the contact point
    and hence every moment arm
- name: joint arc of motion
  min: null
  max: null
  unit: deg
  note: Aero states an MCP limit in radians and H-PAC lists an admissible workspace
    per joint, but the numerics are blank in our scrape
- name: whole-hand size
  min: 200
  max: 200
  unit: mm
  note: human scale used across this batch (Lee 2026 reports 200 mm length at 220
    g; H-PAC uses 1:1 human proportions)
- name: hand mass of comparable tendon prints
  min: 220
  max: 1200
  unit: g
  note: 220 g (Lee 2026), 374 g (Aero 2026), 1100-1200 g for Faive and ORCA in Table
    1 of Wang 2026
- name: DoF per actuator
  min: 2
  max: 3
  unit: ratio
  note: underactuation set by the routing and the joint geometry rather than by control
    (Aero, H-PAC)
- name: print orientation
  min: null
  max: null
  unit: '-'
  note: Aero prints with tree supports; Gilday's goal is a single-piece print that
    skips assembly, which is what makes a rolling joint attractive for a one-brick
    finger
references:
- doi: null
  arxiv: '2410.18633'
  title: Embodied Manipulation with Past and Future Morphologies through an Open Parametric
    Hand Design
  year: 2024
  resolved: true
- doi: null
  arxiv: '2606.13601'
  title: 'MCR-Bionic Hand: Anatomical Structural Priors for Dexterous Manipulation'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2608.28578'
  title: 'Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation
    Learning'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2609.36241'
  title: Design and Validation of an Antagonistic Tendon-Driven Dexterous Robotic
    Hand with Bidirectional Operation
  year: 2026
  resolved: true
- doi: null
  arxiv: '2608.16712'
  title: 'H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation
    for an Underactuated Robotic Hand'
  year: 2026
  resolved: true
tags:
- conform
- stiffen
- grasp
- wrap
confidence: 0.75
status: verified
restricted: false
notes: 'Overlaps ''flexure'' (compliant hinge, no biology) and offers the alternative:
  a rolling cam joint whose stiffness is posture-dependent instead of roughly linear,
  which suits variable pressing force while wiping a curved surface. This is the one
  card with no FDM statement anywhere in the fetched material, so treat the print
  evidence as unstated-process single-piece printing and confirm the material before
  promoting. Gilday 2024 also fabricates an aye-aye hand, and the aye-aye''s highly
  mobile probing middle digit would be a separate ''reach into narrow spaces'' card,
  but none of these hits describes that anatomy, so it is not carded here. The last
  three references support the human-scale and coupling context only, not the rolling
  geometry.'
provenance:
  query: tendon routing hand
  seed: s200
  source: arxiv
  worker: s200
  batch: 1
---

# Rolling-contact joint with posture-dependent stiffness

Organism: Primates (human metacarpophalangeal condylar joint).

Structure. Instead of a pinned hinge, the proximal bone presents a convex condyle that rolls on a concave distal surface, so the contact point migrates through the arc while collateral ligaments and wrapping tendons run over it. Gilday and colleagues build exactly this as non-linear rolling joints in an open parametric hand.

Function. Gives a wide arc of motion with a smoothly varying resistance, and lets posture itself change how stiff the joint is, with no extra actuator, linkage or material switch.

Mechanism. As the contact point moves, the effective moment arm of every tendon and ligament crossing the joint changes with angle, so the same pull yields a different torque and the passive resistance is a function of configuration. Measured on the printed design the effect is large: variable stiffness over two orders of magnitude from one passive structure, with the same low-degree-of-freedom modulating actuation across morphologies.

Scale: organism 20 to 35 mm; proposed brick 15 to 60 mm.

Other print evidence (not FDM):
- Open parametric hand produced as single-piece 3D prints in three morphologies (human, mirrored human with two thumbs, aye-aye), process and material not stated in the abstract, Gilday 2024

References:
- Embodied Manipulation with Past and Future Morphologies through an Open Parametric Hand Design (2024), arXiv:2410.18633
- MCR-Bionic Hand: Anatomical Structural Priors for Dexterous Manipulation (2026), arXiv:2606.13601
- Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation Learning (2026), arXiv:2608.28578
- Design and Validation of an Antagonistic Tendon-Driven Dexterous Robotic Hand with Bidirectional Operation (2026), arXiv:2609.36241
- H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation for an Underactuated Robotic Hand (2026), arXiv:2608.16712

Notes. Overlaps 'flexure' (compliant hinge, no biology) and offers the alternative: a rolling cam joint whose stiffness is posture-dependent instead of roughly linear, which suits variable pressing force while wiping a curved surface. This is the one card with no FDM statement anywhere in the fetched material, so treat the print evidence as unstated-process single-piece printing and confirm the material before promoting. Gilday 2024 also fabricates an aye-aye hand, and the aye-aye's highly mobile probing middle digit would be a separate 'reach into narrow spaces' card, but none of these hits describes that anatomy, so it is not carded here. The last three references support the human-scale and coupling context only, not the rolling geometry.
