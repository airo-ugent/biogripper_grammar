---
id: blk_expanding_contour_cam_tendon_spring
name: Expanding contour cam tendon spring
organism: Vertebrata (limb-joint antagonistic muscle-tendon pair, abstracted by the
  source; the cam itself is an engineered element and no species is named)
structure: 'A nonlinear spring seat formed as an expanding contour cam: a plain linear
  spring is anchored so its free end is forced to travel along a curved, printable
  contour instead of pulling straight. The two antagonistic sides of a joint each
  carry one such cam-spring, and the joint tendons wind onto the cam so the spring
  extension follows the contour.'
function: In the animal, the nonlinear force-deflection of muscle-tendon across a
  joint lets the limb hold a position and set its own impedance independently of that
  position. In the prosthesis the same property is what makes co-contraction change
  stiffness without moving the fingers, so writing can be stiff and an egg can be
  soft.
mechanism: Stiffness is set by the sum of the two cam-spring tangent slopes at the
  working point and position by their difference, so equal pull on both tendons raises
  stiffness with no net joint moment. That decoupling only holds if each spring has
  a nonlinear and typically quadratic deflection-force curve, which is why a linear
  spring alone does not work. The cam contour implements the gradient of that curve,
  turning a stock linear spring into the required characteristic, so the printed contour
  is the design dial for the whole stiffness range.
bio_scale_mm:
- 70.0
- 100.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
parameters:
- name: spring characteristic exponent in F proportional to delta^n
  min: 1.0
  max: 2.0
  unit: dimensionless
  note: source states the antagonistic springs need a nonlinear, 'typically quadratic'
    deflection-force characteristic (n about 2); n = 1 is the linear spring the cam
    is meant to correct
- name: cam expansion ratio, outer to inner moment arm
  min: 1.2
  max: 2.5
  unit: dimensionless
  note: proposed template range; source gives no numeric profile, only that the contour
    sets the force gradient
- name: joint deflection over which the contour is followed
  min: 0
  max: 70
  unit: deg
  note: proposed, matching flexion of an anthropomorphic finger joint; no angle reported
    in the text I read
- name: spring seat travel along the contour
  min: 5
  max: 25
  unit: mm
  note: proposed
- name: cam plate thickness
  min: 2
  max: 5
  unit: mm
  note: proposed; PETG or PLA at two-plus perimeters, TPU nearer 5 mm so the contour
    does not yield
- name: antagonistic spring seats per joint
  min: 2
  max: 4
  unit: count
  note: 2 = agonist/antagonist pair as built; 4 for a two-axis module (my extension,
    not in the source)
- name: spring free length inside the seat
  min: 15
  max: 45
  unit: mm
  note: proposed, to sit inside a palm- or wrist-sized brick
- name: equal-side pretension travel (co-contraction stroke)
  min: 0
  max: 10
  unit: mm
  note: proposed displacement the two Bowden pulls must supply to raise stiffness
    without moving the joint
references:
- doi: 10.3389/fnbot.2022.789210
  arxiv: null
  title: Design, Implementation, and Evaluation of a Variable Stiffness Transradial
    Hand Prosthesis
  year: 2022
  resolved: true
- doi: null
  arxiv: '1910.12569'
  title: Design, Implementation, and Evaluation of a Variable Stiffness Transradial
    Hand Prosthesis
  year: 2019
  resolved: true
tags:
- stiffen
- grasp
- wipe
- scrape
confidence: 0.62
status: verified
restricted: false
notes: 'NEW vs library: no existing card has a cam-shaped nonlinear spring seat. Closest
  are blk_gear_shifted_stepped_stiffness_spring (stepped, not continuous, profile)
  and blk_antagonistic_bowden_cable_stiffness_co (same paper, but that card is the
  Bowden remote-drive topology, not the spring profile); the principle overlaps blk_antagonistic_co_contraction_finger
  and blk_human_finger_agonist_antagonist_tendons. This card''s contribution is the
  printable contour geometry that makes stiffness and position independently controllable.
  I did NOT make cards from the same source''s other two points: springs and motors
  placed proximally behind Bowden cables (duplicates blk_antagonistic_bowden_cable_stiffness_co)
  and hardware impedance modulation staying effective above the servo bandwidth (a
  design principle, not a brick). SCALES: the arXiv v1 text is cut at 20k chars inside
  Section III-A1 and reports no dimensions, cam profile or spring rates, so bio_scale_mm
  is my estimate for an anthropomorphic prosthetic finger joint and print_scale_mm
  my proposal for a cam-plate pair that prints flat with a 2 mm wall; only the exponent
  1-2 is source-grounded. NO PRINT EVIDENCE: the compliant fingers are ''built from
  polyurethane with a low-cost manufacturing process'' whose process is not stated,
  so both evidence lists stay empty and this brick is not FDM-demonstrated. The two
  references are the same work (the hit record lists arXiv 1910.12569 and doi 10.3389/fnbot.2022.789210
  on one entry dated 2019); I read only the arXiv text and attributed 2022 to the
  DOI from its slug and the Frontiers in Neurorobotics venue. Embedded instructions:
  none - the fetched file holds only arXiv page boilerplate.'
provenance:
  query: antagonistic tendon preload stiffness modulation printed finger
  seed: j013
  source: s2
  worker: j013
  batch: 3
---

# Expanding contour cam tendon spring

Organism: Vertebrata (limb-joint antagonistic muscle-tendon pair, abstracted by the source; the cam itself is an engineered element and no species is named).

Structure. A nonlinear spring seat formed as an expanding contour cam: a plain linear spring is anchored so its free end is forced to travel along a curved, printable contour instead of pulling straight. The two antagonistic sides of a joint each carry one such cam-spring, and the joint tendons wind onto the cam so the spring extension follows the contour.

Function. In the animal, the nonlinear force-deflection of muscle-tendon across a joint lets the limb hold a position and set its own impedance independently of that position. In the prosthesis the same property is what makes co-contraction change stiffness without moving the fingers, so writing can be stiff and an egg can be soft.

Mechanism. Stiffness is set by the sum of the two cam-spring tangent slopes at the working point and position by their difference, so equal pull on both tendons raises stiffness with no net joint moment. That decoupling only holds if each spring has a nonlinear and typically quadratic deflection-force curve, which is why a linear spring alone does not work. The cam contour implements the gradient of that curve, turning a stock linear spring into the required characteristic, so the printed contour is the design dial for the whole stiffness range.

Scale: organism 70 to 100 mm; proposed brick 25 to 70 mm.

References:
- Design, Implementation, and Evaluation of a Variable Stiffness Transradial Hand Prosthesis (2022), doi:10.3389/fnbot.2022.789210
- Design, Implementation, and Evaluation of a Variable Stiffness Transradial Hand Prosthesis (2019), arXiv:1910.12569

Notes. NEW vs library: no existing card has a cam-shaped nonlinear spring seat. Closest are blk_gear_shifted_stepped_stiffness_spring (stepped, not continuous, profile) and blk_antagonistic_bowden_cable_stiffness_co (same paper, but that card is the Bowden remote-drive topology, not the spring profile); the principle overlaps blk_antagonistic_co_contraction_finger and blk_human_finger_agonist_antagonist_tendons. This card's contribution is the printable contour geometry that makes stiffness and position independently controllable. I did NOT make cards from the same source's other two points: springs and motors placed proximally behind Bowden cables (duplicates blk_antagonistic_bowden_cable_stiffness_co) and hardware impedance modulation staying effective above the servo bandwidth (a design principle, not a brick). SCALES: the arXiv v1 text is cut at 20k chars inside Section III-A1 and reports no dimensions, cam profile or spring rates, so bio_scale_mm is my estimate for an anthropomorphic prosthetic finger joint and print_scale_mm my proposal for a cam-plate pair that prints flat with a 2 mm wall; only the exponent 1-2 is source-grounded. NO PRINT EVIDENCE: the compliant fingers are 'built from polyurethane with a low-cost manufacturing process' whose process is not stated, so both evidence lists stay empty and this brick is not FDM-demonstrated. The two references are the same work (the hit record lists arXiv 1910.12569 and doi 10.3389/fnbot.2022.789210 on one entry dated 2019); I read only the arXiv text and attributed 2022 to the DOI from its slug and the Frontiers in Neurorobotics venue. Embedded instructions: none - the fetched file holds only arXiv page boilerplate.
