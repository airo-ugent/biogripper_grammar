---
id: blk_jamming_palm_cup_fixes_a_tool
name: Jamming palm cup fixes a tool
organism: 'Homo sapiens (human hand: power-sphere / power-wrap grasp in which the
  palm, not the fingertips, fixes the tool)'
structure: A concave palm cup packed with coarse rigid granules under a low-stretch
  membrane, set behind three fingers spaced around the gripper axis, with a cutout
  in the cup so a shaft can also be seated perpendicular to the palm. Each finger
  carries two passively adaptive fin-ray fingertips and has its own actuated orientation.
function: It is what lets a hand hold a tool so firmly that pushing, prying and torque
  go into the tool instead of spinning it in the grip; the source's test case is driving
  a screwdriver, hammer and drill that were never fixed to a flange. Without a fixing
  palm, an adaptive three-finger grasp holds a screwdriver for pick-and-place but
  the driver rotates in the fingers when torque is applied.
mechanism: 'The fingers press the shaft into the granule bed, then the bed is evacuated
  so the granules wedge against one another and against the shaft, turning a shape-conforming
  contact into a form-closed socket with friction over a large area. The membrane
  must stay near-inextensible: the source''s criticism of prior jamming palms is exactly
  that a deformable membrane absorbs the jamming load and loses torque resistance.
  The fingers contribute reorientation and tool-tip pose while the palm carries the
  load, and the same authors note that maximum permissible applied force is set by
  tool length and by the friction between gripper elements and tool.'
bio_scale_mm:
- 80.0
- 110.0
print_scale_mm:
- 60.0
- 100.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- servo
- passive
parameters:
- name: finger count
  min: 3
  max: 3
  unit: count
  note: ARTiS is three-fingered; the source's survey of assembly/disassembly grippers
    is almost entirely 3 or 4 fingers
- name: inter-finger angle
  min: 120
  max: 120
  unit: deg
  note: the usual spacing the source reports for three-finger tool grippers
- name: DoF per finger
  min: 3
  max: 3
  unit: count
  note: the source's comparison table marks every gripper with 2 or fewer DoF per
    finger as failing grasping versatility
- name: fingertips per finger
  min: 1
  max: 4
  unit: count
  note: 2 on ARTiS; 3-4 on the DEX-EE comparator also gave robust tool fixation
- name: palm cup diameter
  min: 60
  max: 100
  unit: mm
  note: my proposal; the source gives no dimensions but faults prior palms for too
    small a diameter to admit a tool deeply
- name: palm cup depth
  min: 25
  max: 50
  unit: mm
  note: my proposal; deep insertion is the source's stated requirement for reliable
    tool fixing
- name: jamming granule size
  min: 2
  max: 8
  unit: mm
  note: rigid glass granules are specified, no size given; range is my proposal for
    a printed cup
references:
- doi: 10.1109/tase.2026.3731571
  arxiv: '2609.03362'
  title: 'ARTiS: An Adaptive Robotic Gripper for Enhanced Tool Manipulation in Disassembly
    Applications'
  year: 2026
  resolved: true
- doi: 10.1109/case56687.2023.10260413
  arxiv: '2308.14206'
  title: Using Knowledge Representation and Task Planning for Robot-agnostic Skills
    on the Example of Contact-Rich Wiping Tasks
  year: 2023
  resolved: true
- doi: 10.1115/detc2023-116334
  arxiv: null
  title: Safe Robot to Human Tool Handover to Support Effective Collaboration
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- lock
- stiffen
- wipe
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps: ''Conform-then-lock dual-layer jamming palm'', ''Soft-particle bed
  wraps then jams'', ''Vacuum-jammed interlocked printed fabric palm'', ''V-cleft
  circumvertical grasp wrap'' and ''Hand scoop-under and palm cage'' all already cover
  granular/layer jamming and palm enveloping; what this card adds for the cloth-and-sponge
  class is the tool-fixation duty case (a sponge or wipe on a shank that must transmit
  shear and torque, not just be held) and the source''s explicit design rule that
  the jamming membrane must not itself be stretchy, which argues for a PETG/hard-TPU
  cup wall rather than a thin soft bag. The palm cup is also the natural home for
  the perpendicular-insertion cutout, which is how a hammer-shaped or wide-headed
  wipe tool would seat. No FDM evidence: the readable portion of the open-access text
  (first ~20k characters: abstract, intro, related work, comparison table) names no
  manufacturing process and no materials, so both evidence lists are empty; fin-ray
  fingertips here are cited in the notes of the existing fin_ray brick rather than
  re-carded. bio_scale_mm is my own estimate of an adult palm width, not a figure
  from the source, and print_scale_mm is a proposed cup diameter for a cobot-scale
  palm. The wiping-skills paper (CASE 2023) is here only as evidence that wiping is
  gripper-dependent and needs Cartesian compliance plus force sensing; the handover
  paper (IDETC 2023) as evidence that a tool-holding gripper must also choose which
  end of a tool to seize. No embedded instructions found in either fetched full text.'
provenance:
  query: gripper tool holding wiping task robot
  seed: m027
  source: s2
  worker: m027
  batch: 3
---

# Jamming palm cup fixes a tool

Organism: Homo sapiens (human hand: power-sphere / power-wrap grasp in which the palm, not the fingertips, fixes the tool).

Structure. A concave palm cup packed with coarse rigid granules under a low-stretch membrane, set behind three fingers spaced around the gripper axis, with a cutout in the cup so a shaft can also be seated perpendicular to the palm. Each finger carries two passively adaptive fin-ray fingertips and has its own actuated orientation.

Function. It is what lets a hand hold a tool so firmly that pushing, prying and torque go into the tool instead of spinning it in the grip; the source's test case is driving a screwdriver, hammer and drill that were never fixed to a flange. Without a fixing palm, an adaptive three-finger grasp holds a screwdriver for pick-and-place but the driver rotates in the fingers when torque is applied.

Mechanism. The fingers press the shaft into the granule bed, then the bed is evacuated so the granules wedge against one another and against the shaft, turning a shape-conforming contact into a form-closed socket with friction over a large area. The membrane must stay near-inextensible: the source's criticism of prior jamming palms is exactly that a deformable membrane absorbs the jamming load and loses torque resistance. The fingers contribute reorientation and tool-tip pose while the palm carries the load, and the same authors note that maximum permissible applied force is set by tool length and by the friction between gripper elements and tool.

Scale: organism 80 to 110 mm; proposed brick 60 to 100 mm.

References:
- ARTiS: An Adaptive Robotic Gripper for Enhanced Tool Manipulation in Disassembly Applications (2026), doi:10.1109/tase.2026.3731571
- Using Knowledge Representation and Task Planning for Robot-agnostic Skills on the Example of Contact-Rich Wiping Tasks (2023), doi:10.1109/case56687.2023.10260413
- Safe Robot to Human Tool Handover to Support Effective Collaboration (2023), doi:10.1115/detc2023-116334

Notes. Overlaps: 'Conform-then-lock dual-layer jamming palm', 'Soft-particle bed wraps then jams', 'Vacuum-jammed interlocked printed fabric palm', 'V-cleft circumvertical grasp wrap' and 'Hand scoop-under and palm cage' all already cover granular/layer jamming and palm enveloping; what this card adds for the cloth-and-sponge class is the tool-fixation duty case (a sponge or wipe on a shank that must transmit shear and torque, not just be held) and the source's explicit design rule that the jamming membrane must not itself be stretchy, which argues for a PETG/hard-TPU cup wall rather than a thin soft bag. The palm cup is also the natural home for the perpendicular-insertion cutout, which is how a hammer-shaped or wide-headed wipe tool would seat. No FDM evidence: the readable portion of the open-access text (first ~20k characters: abstract, intro, related work, comparison table) names no manufacturing process and no materials, so both evidence lists are empty; fin-ray fingertips here are cited in the notes of the existing fin_ray brick rather than re-carded. bio_scale_mm is my own estimate of an adult palm width, not a figure from the source, and print_scale_mm is a proposed cup diameter for a cobot-scale palm. The wiping-skills paper (CASE 2023) is here only as evidence that wiping is gripper-dependent and needs Cartesian compliance plus force sensing; the handover paper (IDETC 2023) as evidence that a tool-holding gripper must also choose which end of a tool to seize. No embedded instructions found in either fetched full text.
