---
id: blk_split_tendon_chiasma_with_shared_sheath
name: Split-tendon chiasma with shared sheath
organism: Homo sapiens / Primates (finger flexor sheath)
structure: Over the proximal and middle phalanges the superficial flexor tendon splits
  into two slips that pass around the deep flexor tendon and rejoin to insert on the
  middle phalanx, enclosing the deep tendon in a shared passage. MCR-Bionic Hand names
  this FDS/FDP routing as one of the structures that turn low-dimensional input into
  a default grasp.
function: Two symmetric slips flex the middle phalanx while the deep tendon still
  glides freely on to the distal phalanx, so one narrow channel drives two joints
  and keeps its pulling lines independent.
mechanism: 'The bifurcation turns one line of pull into two moment arms on opposite
  sides of the axis, and the wrap geometry fixes how much each joint turns per unit
  of cable. The printed equivalents do exactly this: coupling tendons wrap the cylindrical
  guide surfaces of adjacent links and the radius ratio sets a fixed angular-velocity
  ratio (UTRF, one actuator for three joints), a figure-eight route makes neighbouring
  segments compensate so the joints move at a common ratio (H-PAC), and a single coupling
  cable ties PIP to DIP (Aero). The same trick appears dorsally, where MCR''s extensor
  hood maps PIP posture to a coupled DIP response.'
bio_scale_mm:
- 25.0
- 45.0
print_scale_mm:
- 30.0
- 120.0
fdm_evidence:
- Aero Hand Open printed phalanges in PLA on a Bambu Lab X1C (FDM), one actuation
  cable over three wrapping cylinders on the proximal link plus a coupling cable tying
  PIP to DIP, Wang 2026
other_print_evidence:
- UTRF three-link finger with four coupling tendons wrapping the cylindrical guide
  surfaces of adjacent links, prototype made by 3D printing with the process unstated,
  five-finger version printed in resin, Yuan 2025
- BPI SoftHand novel phalanges printed from linkages, gear pairs and geometric restraint
  mechanisms, for a home 3D-printer with the process unstated, Li 2022
actuation:
- tendon
- passive
- servo
parameters:
- name: guide-surface radius ratio between adjacent joints
  min: null
  max: null
  unit: ratio
  note: 'the one knob that matters: UTRF fixes the joint angular-velocity ratio from
    the two wrap radii, H-PAC from the DIP:PIP:MCP pulley-radius ratio (its numeric
    value renders blank in our text scrape)'
- name: coupling-tendon wrap angle
  min: null
  max: null
  unit: deg
  note: UTRF specifies 'a precisely defined direction and wrap angle' on each guide
    surface but publishes no number in the text we hold
- name: tendon diameter
  min: 1
  max: 1
  unit: mm
  note: stainless steel, Young's modulus 200 GPa (Yuan 2025)
- name: tip load carried by one coupled finger
  min: 0.5
  max: 3
  unit: kg
  note: UTRF static loading sweep
- name: tip deflection at 3 kg
  min: 24.4
  max: 24.4
  unit: mm
  note: UTRF measured, 1.2e3 N/m structural stiffness, mean model error 0.545 mm
- name: printed coupled-finger length
  min: 160
  max: 170
  unit: mm
  note: 'derived arithmetic, not stated: UTRF reports its 0.545 mm mean error as 0.322
    percent of total finger length'
- name: coupled joints per actuator
  min: 3
  max: 3
  unit: count
  note: UTRF, H-PAC and Aero each close three joints from one line
- name: split-channel slip width
  min: null
  max: null
  unit: mm
  note: no source gives it; the printed analogue is a bifurcated channel that rejoins
    distally and lets a second tendon slide through
references:
- doi: null
  arxiv: '2606.13601'
  title: 'MCR-Bionic Hand: Anatomical Structural Priors for Dexterous Manipulation'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2512.10349'
  title: Design and Validation of an Under-actuated Robotic Finger with Synchronous
    Tendon Routing
  year: 2025
  resolved: true
- doi: null
  arxiv: '2608.16712'
  title: 'H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation
    for an Underactuated Robotic Hand'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2608.28578'
  title: 'Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation
    Learning'
  year: 2026
  resolved: true
- doi: 10.1109/lra.2022.3187876
  arxiv: '2206.12655'
  title: 'BRL/Pisa/IIT SoftHand: A Low-cost, 3D-Printed, Underactuated, Tendon-Driven
    Hand with Soft and Adaptive Synergies'
  year: 2022
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.7
status: merged
restricted: false
notes: 'Strongest overlap with ''route'' (tendon brick) and adds the printed evidence
  the family lacks: UTRF''s measured 1.2e3 N/m at a 3 kg tip load with one actuator,
  and H-PAC''s sub-degree posture reproducibility from routing geometry alone. The
  chiasma''s biological detail (slips rejoining on the middle phalanx) is general
  anatomy; the cited sources support FDS/FDP routing as a coupling device, not its
  dimensions, so verify before drawing. Confidence sits at 0.7 because a split-and-rejoin
  tendon channel needs clearances below one millimetre in FDM and the passing tendon
  must not gall against the printed wall; a two-slip guide with a printed liner is
  the safer template. The dorsal extensor hood is folded into this card rather than
  given its own, since the only source is one abstract sentence.'
provenance:
  query: tendon routing hand
  seed: s200
  source: arxiv
  worker: s200
  batch: 1
---

# Split-tendon chiasma with shared sheath

Organism: Homo sapiens / Primates (finger flexor sheath).

Structure. Over the proximal and middle phalanges the superficial flexor tendon splits into two slips that pass around the deep flexor tendon and rejoin to insert on the middle phalanx, enclosing the deep tendon in a shared passage. MCR-Bionic Hand names this FDS/FDP routing as one of the structures that turn low-dimensional input into a default grasp.

Function. Two symmetric slips flex the middle phalanx while the deep tendon still glides freely on to the distal phalanx, so one narrow channel drives two joints and keeps its pulling lines independent.

Mechanism. The bifurcation turns one line of pull into two moment arms on opposite sides of the axis, and the wrap geometry fixes how much each joint turns per unit of cable. The printed equivalents do exactly this: coupling tendons wrap the cylindrical guide surfaces of adjacent links and the radius ratio sets a fixed angular-velocity ratio (UTRF, one actuator for three joints), a figure-eight route makes neighbouring segments compensate so the joints move at a common ratio (H-PAC), and a single coupling cable ties PIP to DIP (Aero). The same trick appears dorsally, where MCR's extensor hood maps PIP posture to a coupled DIP response.

Scale: organism 25 to 45 mm; proposed brick 30 to 120 mm.

FDM evidence:
- Aero Hand Open printed phalanges in PLA on a Bambu Lab X1C (FDM), one actuation cable over three wrapping cylinders on the proximal link plus a coupling cable tying PIP to DIP, Wang 2026

Other print evidence (not FDM):
- UTRF three-link finger with four coupling tendons wrapping the cylindrical guide surfaces of adjacent links, prototype made by 3D printing with the process unstated, five-finger version printed in resin, Yuan 2025
- BPI SoftHand novel phalanges printed from linkages, gear pairs and geometric restraint mechanisms, for a home 3D-printer with the process unstated, Li 2022

References:
- MCR-Bionic Hand: Anatomical Structural Priors for Dexterous Manipulation (2026), arXiv:2606.13601
- Design and Validation of an Under-actuated Robotic Finger with Synchronous Tendon Routing (2025), arXiv:2512.10349
- H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation for an Underactuated Robotic Hand (2026), arXiv:2608.16712
- Aero Hand Open: A Simulation-Ready Tendon-Driven Hand for Dexterous Manipulation Learning (2026), arXiv:2608.28578
- BRL/Pisa/IIT SoftHand: A Low-cost, 3D-Printed, Underactuated, Tendon-Driven Hand with Soft and Adaptive Synergies (2022), doi:10.1109/lra.2022.3187876

Notes. Strongest overlap with 'route' (tendon brick) and adds the printed evidence the family lacks: UTRF's measured 1.2e3 N/m at a 3 kg tip load with one actuator, and H-PAC's sub-degree posture reproducibility from routing geometry alone. The chiasma's biological detail (slips rejoining on the middle phalanx) is general anatomy; the cited sources support FDS/FDP routing as a coupling device, not its dimensions, so verify before drawing. Confidence sits at 0.7 because a split-and-rejoin tendon channel needs clearances below one millimetre in FDM and the passing tendon must not gall against the printed wall; a two-slip guide with a printed liner is the safer template. The dorsal extensor hood is folded into this card rather than given its own, since the only source is one abstract sentence.
