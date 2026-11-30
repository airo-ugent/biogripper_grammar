---
id: blk_torsion_decoupled_hook_grasp_finger_base
name: Torsion-decoupled hook-grasp finger base
organism: Homo sapiens (human hand; the source calls its modes anthropomorphic and
  lists hook among them)
structure: In a human hook grasp the finger joints flex to a closed arc and the fingers
  work as one unit with the thumb idle, so the load hangs under the curled fingers
  instead of between pad and pad. The source's version is a tendon-bent soft finger
  with a layer-jamming stack in its body, mounted on a base rotating shaft, with an
  octopus-mimicking sucker at the fingertip.
function: The hook grasp carries and drags on a hold without needing precision pinch,
  and it catches loops, edges and undercuts that a flat pad slides off. In the gripper
  it is one of four modes (wrap, pinch, hook, suck) that one finger body has to reach
  for textile and package handling.
mechanism: A tendon curls the finger and the layer-jamming structure freezes it at
  that curvature, so the hook arc is set with no rigid joint in it. A torsional spring
  on the base shaft decouples the bending deformation from relative rotation about
  the shaft, so the arc can be aimed at the cloth while its curvature is held, and
  the same spring returns the finger when the tendon relaxes. The caught loop or cloth
  edge then sits inside the arc and is carried in bending by the jammed body rather
  than by surface friction.
bio_scale_mm:
- 70.0
- 190.0
print_scale_mm:
- 45.0
- 110.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- vacuum
parameters:
- name: finger_count
  min: 4
  max: 4
  unit: fingers
  note: 'source: four modular soft fingers in the gripper'
- name: grasping_modes
  min: 4
  max: 4
  unit: modes
  note: 'source: wrap, pinch, hook, suck'
- name: control_modes
  min: 3
  max: 3
  unit: modes
  note: 'source: three control modes realize the four grasping modes, i.e. the hook
    is a software-selectable state of one finger, not separate hardware'
- name: base_torsion_decoupling
  min: null
  max: null
  unit: N.m/rad
  note: the source states the function (torsional spring on the base shaft separates
    bending from rotation) but gives no stiffness; measure it on the brick
- name: hook_arc_inner_radius_mm
  min: 15
  max: 45
  unit: mm
  note: proposed; the throat a cloth loop or edge hangs in, scaled so one curled finger
    spans a printed cloth pile height
- name: finger_length_mm
  min: 45
  max: 110
  unit: mm
  note: proposed for a cobot finger including its base sleeve; no dimension in the
    abstract
- name: fingertip_sucker_diameter_mm
  min: null
  max: null
  unit: mm
  note: octopus-mimicking vacuum sucker is installed in the fingertip; size not stated
    in the text I read
- name: stiffness_switch_ratio
  min: null
  max: null
  unit: '-'
  note: variable stiffness is proved by finite element simulation in the source, but
    the magnitude is not in the abstract
references:
- doi: 10.1089/soro.2020.0065
  arxiv: null
  title: Multimode Grasping Soft Gripper Achieved by Layer Jamming Structure and Tendon-Driven
    Mechanism
  year: 2021
  resolved: true
tags:
- grasp
- capture
- stiffen
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'ABSTRACT ONLY - I had no open-access text for this hit, so it carries no numeric
  source values and the four proposed parameters are flagged as mine. bio_scale_mm
  70-190 mm is general human-hand scale for the flexed-finger group, not a source
  measurement; print_scale_mm 45-110 mm is one printed finger plus its base sleeve,
  deliberately in the same band as the 30-90 mm printed jamming fingers already in
  the library. OVERLAP: strong - blk_cross_layer_jamming_finger_body already lists
  hook among the human-hand modes of a stiffness-switching finger, and blk_rotational_layer_jamming_printed_finger
  and jamming_string cover the jamming body; what this card adds over those three
  is the base-joint idea (a torsional spring that decouples finger bending from base
  rotation), which no existing card carries, so it belongs to the finger_root / segment
  family rather than to a tip. Whole-appendage hooks (sloth hook-claw passive anchor,
  perching claw hook form closure) are the biological cousins. The same paper''s octopus-mimicking
  fingertip sucker was NOT carded: it is off my class (hooks) and the sucker family
  already has four verified cards. The other hit ''SORO-2020-0065-ver9-Fang_1P 1..18''
  (2021) is the same paper''s landing sheet with an empty abstract and adds nothing
  citable. Neither list of printing evidence is empty by inference: nothing in the
  abstract says the fingers were printed.'
provenance:
  query: hook gripper textile grasping industrial
  seed: o010
  source: s2
  worker: o010
  batch: 2
---

# Torsion-decoupled hook-grasp finger base

Organism: Homo sapiens (human hand; the source calls its modes anthropomorphic and lists hook among them).

Structure. In a human hook grasp the finger joints flex to a closed arc and the fingers work as one unit with the thumb idle, so the load hangs under the curled fingers instead of between pad and pad. The source's version is a tendon-bent soft finger with a layer-jamming stack in its body, mounted on a base rotating shaft, with an octopus-mimicking sucker at the fingertip.

Function. The hook grasp carries and drags on a hold without needing precision pinch, and it catches loops, edges and undercuts that a flat pad slides off. In the gripper it is one of four modes (wrap, pinch, hook, suck) that one finger body has to reach for textile and package handling.

Mechanism. A tendon curls the finger and the layer-jamming structure freezes it at that curvature, so the hook arc is set with no rigid joint in it. A torsional spring on the base shaft decouples the bending deformation from relative rotation about the shaft, so the arc can be aimed at the cloth while its curvature is held, and the same spring returns the finger when the tendon relaxes. The caught loop or cloth edge then sits inside the arc and is carried in bending by the jammed body rather than by surface friction.

Scale: organism 70 to 190 mm; proposed brick 45 to 110 mm.

References:
- Multimode Grasping Soft Gripper Achieved by Layer Jamming Structure and Tendon-Driven Mechanism (2021), doi:10.1089/soro.2020.0065

Notes. ABSTRACT ONLY - I had no open-access text for this hit, so it carries no numeric source values and the four proposed parameters are flagged as mine. bio_scale_mm 70-190 mm is general human-hand scale for the flexed-finger group, not a source measurement; print_scale_mm 45-110 mm is one printed finger plus its base sleeve, deliberately in the same band as the 30-90 mm printed jamming fingers already in the library. OVERLAP: strong - blk_cross_layer_jamming_finger_body already lists hook among the human-hand modes of a stiffness-switching finger, and blk_rotational_layer_jamming_printed_finger and jamming_string cover the jamming body; what this card adds over those three is the base-joint idea (a torsional spring that decouples finger bending from base rotation), which no existing card carries, so it belongs to the finger_root / segment family rather than to a tip. Whole-appendage hooks (sloth hook-claw passive anchor, perching claw hook form closure) are the biological cousins. The same paper's octopus-mimicking fingertip sucker was NOT carded: it is off my class (hooks) and the sucker family already has four verified cards. The other hit 'SORO-2020-0065-ver9-Fang_1P 1..18' (2021) is the same paper's landing sheet with an empty abstract and adds nothing citable. Neither list of printing evidence is empty by inference: nothing in the abstract says the fingers were printed.
