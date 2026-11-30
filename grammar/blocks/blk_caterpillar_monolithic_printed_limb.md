---
id: blk_caterpillar_monolithic_printed_limb
name: Caterpillar monolithic printed limb chain
organism: Lepidoptera larvae (moth and butterfly caterpillars), thoracic legs plus
  abdominal prolegs and anal pad on a soft monolithic body
structure: A single soft body produced as one piece, printed directly or cast in an
  elastomer, with its actuator channels left inside it and interchangeable limb modules
  plugging into it; Umedachi's builds are electrically driven by shape-memory-alloy
  microcoils or motor tendons and need no pneumatics or fluidics.
function: Lets the animal hold on at two places at once, arch and shorten its middle,
  then re-grip, so it can inch over uneven ground, steer, and climb steep inclines
  where a smooth continuous wave would slip.
mechanism: 'Alternating anchor groups (front legs, then rear prolegs and anal pad)
  carry the load while the middle shortens, so progress needs only two contact patches
  and no directional friction at all. Softness is the enabling feature, because the
  body complies with the surface so each contact patch conforms and the coordination
  tolerance widens. Horchler quantified the same trade on a mesh worm: slip was explained
  by imprecision larger than the tolerance that friction and body compliance provide,
  with the advancing segments needing to be lifted clear.'
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- modular and monolithic Softworm bodies made by direct 3D printing, filament and
  process not stated in the abstract, Umedachi 2016
- elastomeric polymer Softworm bodies fabricated by casting, Umedachi 2016
- printed worm-like robot prototype 40 mm in diameter, process not stated, Boxerbaum
  2012
actuation:
- sma
- tendon
- servo
- passive
- other
parameters:
- name: limb_modules
  min: 2
  max: 6
  unit: count
  note: Umedachi states modules combine to make multi-limbed devices; an inching gait
    needs at least two anchor groups
- name: body_diameter_mm
  min: 10
  max: 100
  unit: mm
  note: 10 mm is Niiyama's printed worm diameter and 40 mm Boxerbaum's printed prototype;
    the upper bound is my proposal for a finger-sized chain
- name: assembly_steps
  min: 1
  max: 1
  unit: count
  note: monolithic designs are chosen for requiring little assembly, so the brick
    should print as one part
- name: actuator_type
  min: null
  max: null
  unit: '-'
  note: shape-memory-alloy microcoil, motor tendon, or electroactive polymer - the
    source says the body can be modified to accept other muscle-like actuators
- name: incline_climb_deg
  min: null
  max: null
  unit: deg
  note: the abstract claims steep-incline climbing without pneumatics but gives no
    angle; a template should sweep body softness against climb angle
- name: gait_modes
  min: 3
  max: 4
  unit: count
  note: crawl, inch, roll and steered turning reported for the same body
references:
- doi: 10.1088/1748-3190/11/2/025001
  arxiv: null
  title: 'Softworms: the design and control of non-pneumatic, 3D-printed, deformable
    robots'
  year: 2016
  resolved: true
- doi: 10.1089/soro.2015.0010
  arxiv: null
  title: 'Peristaltic Locomotion of a Modular Mesh-Based Worm Robot: Precision, Compliance,
    and Friction'
  year: 2015
  resolved: true
- doi: 10.1039/d2sm00882c
  arxiv: null
  title: A 3D printed hydrostatic skeleton for an earthworm-inspired soft burrowing
    robot
  year: 2022
  resolved: true
tags:
- conform
- wrap
- lock
- reach
- grasp
confidence: 0.6
status: verified
restricted: false
notes: 'Carded for two claims the abstract supports and the library lacks: a deformable
  body can be electrically actuated (shape-memory-alloy microcoil or tendon) with
  no pneumatics, and it can be monolithic, printed or cast as one piece with little
  assembly, which is the printability argument for a fingertip brick. fdm_evidence
  is empty because the abstract says only ''direct 3D printing'' without naming fused
  filament and lists casting as the alternative route, so both sit in other_print_evidence.
  bio_scale_mm 10-60 mm is the printed body scale, not anatomy - no source in this
  seed gives caterpillar dimensions. print_scale_mm 40-120 mm: a two-anchor monolithic
  limb chain long enough to span a gripper finger and act as a wrap-around clamp on
  a rail or pipe. Overlap: flexure (pitch 10-16 mm) and vertebra (pitch 3-20 mm) already
  cover modular printed chains, and pad_microspine already carries the Lepidoptera
  larval leg-spine hook angle, so this card adds only the whole-body inching contact
  rule (two anchors, arch, re-grip) and the non-pneumatic electrically driven printed
  body. Weakest card in the set: I saw the abstract only, so no stiffness, force or
  geometry number could be recorded, and Horchler''s 25.8 cm/min on plywood is the
  nearest quantitative support.'
provenance:
  query: peristaltic worm robot 3D printed
  seed: c017
  source: openalex
  worker: c017
  batch: 4
---

# Caterpillar monolithic printed limb chain

Organism: Lepidoptera larvae (moth and butterfly caterpillars), thoracic legs plus abdominal prolegs and anal pad on a soft monolithic body.

Structure. A single soft body produced as one piece, printed directly or cast in an elastomer, with its actuator channels left inside it and interchangeable limb modules plugging into it; Umedachi's builds are electrically driven by shape-memory-alloy microcoils or motor tendons and need no pneumatics or fluidics.

Function. Lets the animal hold on at two places at once, arch and shorten its middle, then re-grip, so it can inch over uneven ground, steer, and climb steep inclines where a smooth continuous wave would slip.

Mechanism. Alternating anchor groups (front legs, then rear prolegs and anal pad) carry the load while the middle shortens, so progress needs only two contact patches and no directional friction at all. Softness is the enabling feature, because the body complies with the surface so each contact patch conforms and the coordination tolerance widens. Horchler quantified the same trade on a mesh worm: slip was explained by imprecision larger than the tolerance that friction and body compliance provide, with the advancing segments needing to be lifted clear.

Scale: organism 10 to 60 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- modular and monolithic Softworm bodies made by direct 3D printing, filament and process not stated in the abstract, Umedachi 2016
- elastomeric polymer Softworm bodies fabricated by casting, Umedachi 2016
- printed worm-like robot prototype 40 mm in diameter, process not stated, Boxerbaum 2012

References:
- Softworms: the design and control of non-pneumatic, 3D-printed, deformable robots (2016), doi:10.1088/1748-3190/11/2/025001
- Peristaltic Locomotion of a Modular Mesh-Based Worm Robot: Precision, Compliance, and Friction (2015), doi:10.1089/soro.2015.0010
- A 3D printed hydrostatic skeleton for an earthworm-inspired soft burrowing robot (2022), doi:10.1039/d2sm00882c

Notes. Carded for two claims the abstract supports and the library lacks: a deformable body can be electrically actuated (shape-memory-alloy microcoil or tendon) with no pneumatics, and it can be monolithic, printed or cast as one piece with little assembly, which is the printability argument for a fingertip brick. fdm_evidence is empty because the abstract says only 'direct 3D printing' without naming fused filament and lists casting as the alternative route, so both sit in other_print_evidence. bio_scale_mm 10-60 mm is the printed body scale, not anatomy - no source in this seed gives caterpillar dimensions. print_scale_mm 40-120 mm: a two-anchor monolithic limb chain long enough to span a gripper finger and act as a wrap-around clamp on a rail or pipe. Overlap: flexure (pitch 10-16 mm) and vertebra (pitch 3-20 mm) already cover modular printed chains, and pad_microspine already carries the Lepidoptera larval leg-spine hook angle, so this card adds only the whole-body inching contact rule (two anchors, arch, re-grip) and the non-pneumatic electrically driven printed body. Weakest card in the set: I saw the abstract only, so no stiffness, force or geometry number could be recorded, and Horchler's 25.8 cm/min on plywood is the nearest quantitative support.
