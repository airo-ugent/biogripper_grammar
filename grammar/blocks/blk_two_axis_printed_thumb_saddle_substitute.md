---
id: blk_two_axis_printed_thumb_saddle_substitute
name: Two-axis printed thumb saddle substitute
organism: Homo sapiens (trapeziometacarpal CMC saddle joint of the thumb)
structure: A thumb base printed as two separate serial revolute axes (abduction/adduction
  then flexion/extension) instead of one saddle surface, with a compact parallelogram
  four-bar standing in for the CMC flexion axis because of room at the base, and an
  anti-parallelogram coupling the thumb tip joint to the knuckle. ORCA's alternative
  is to keep four axes and instead set the whole thumb rotated (supinated) out of
  the palm plane.
function: 'Opposition: bringing the thumb tip to every finger tip, which is the human
  test the sources score with the Kapandji chart and the reason a gripper can pinch
  as well as wrap.'
mechanism: Two orthogonal printed axes reproduce the saddle's two translational freedoms
  but not its coupled axial rotation, so the extreme opposition reaches fail; BiDexHand
  scores 9 of 11 Kapandji positions and names exactly which two it loses (pose 0 near
  the index root, pose 8 near the little-finger PIP) to the decoupled serial CMC rather
  than a composite joint. Rotating the thumb's mount, as ORCA does, buys opposability
  with geometry instead of another axis, and ORCA also gives the thumb a 45/45 deg
  abduction joint plus a 48/53 deg CMC pair.
bio_scale_mm:
- 35.0
- 65.0
print_scale_mm:
- 40.0
- 65.0
fdm_evidence: []
other_print_evidence:
- Thumb phalanges, CMC parallelogram four-bar and MCP/IP anti-parallelogram, 3D-printed
  (process and filament unstated), Weng 2025
- ORCA four-DoF opposable thumb printed as part of a 3D-printed hand, PLA named as
  the printed structural material without naming the process, Christoph 2025
actuation:
- tendon
- servo
- passive
parameters:
- name: Thumb IP flexion / extension
  min: 20
  max: 100
  unit: deg
  note: 'ORCA Table I: 100 flexion, 20 extension; human 80 per Ruka-v2 Table 2'
- name: Thumb MCP flexion / extension
  min: 20
  max: 115
  unit: deg
  note: ORCA Table I; human 56 per Ruka-v2 Table 2
- name: Thumb abduction / adduction
  min: 45
  max: 45
  unit: deg
  note: ORCA Table I gives 45 deg each way for the thumb ABD joint, versus 30 deg
    each way for fingers 2-5
- name: Thumb CMC flexion / extension
  min: 48
  max: 53
  unit: deg
  note: 'ORCA Table I: 48 flexion, 53 extension'
- name: CMC axis layout
  min: 2
  max: 2
  unit: count
  note: two serial decoupled revolute axes as the printed substitute for one saddle;
    BiDexHand uses 4 DoF on the thumb, ORCA 4 DoF plus a supinated mount
- name: Kapandji positions reached
  min: 9
  max: 11
  unit: count
  note: BiDexHand reaches 9 of 11; the two misses (0 and 8) are attributed to the
    two-axis CMC, which is the acceptance test a printed thumb-base template should
    be swept against
- name: Thumb mount supination
  min: null
  max: null
  unit: deg
  note: ORCA positions the thumb with a supination on the palm; the numeric value
    sits in inline math that the HTML extraction dropped, so do not trust any number
    here
- name: Tip force at the thumb
  min: 2.14
  max: 2.2
  unit: N
  note: BiDexHand measured fingertip force, the load case for a printed CMC link
references:
- doi: null
  arxiv: '2504.14712'
  title: 'BiDexHand: Design and Evaluation of an Open-Source 16-DoF Biomimetic Dexterous
    Hand'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2504.04259'
  title: 'ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic
    Hand for Uninterrupted Dexterous Task Learning'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2604.09294'
  title: A Benchmark of Dexterity for Anthropomorphic Robotic Hands
  year: 2026
  resolved: true
- doi: null
  arxiv: '2603.26660'
  title: 'Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction
    for Robot Learning'
  year: 2026
  resolved: true
tags:
- grasp
- conform
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: mechanism is already represented by blk_thumb_saddle_cmc_opposition_joint
  (library root brick `finger_root`), blk_coaxial_direct_driven_thumb_cmc and blk_saddle_thumb_with_cable_crossed.
  What this card adds is the failure boundary with numbers: which opposition poses
  a two-axis printed substitute loses, and the ORCA angle table for all four thumb
  axes, which none of those cards carries - so it reads as a merge candidate rather
  than a new brick. POMDAR is cited as the abstract-level argument that hand dexterity
  should be scored as task throughput against taxonomy-derived motions (it is an ETH/SRL
  benchmark from the ORCA group, with mechanical scaffolding to constrain task motion);
  abstract only, not a printing reference. Ruka-v2 contributes only the human comparison
  angles in its Table 2. print_scale_mm sized as a thumb base module that can carry
  a Dynamixel-class or RM-class servo at the palm edge; confidence capped below the
  abduction card because the sources give axes and angles but no link dimensions or
  wall thicknesses.'
provenance:
  query: open-source dexterous hand
  seed: v012
  source: arxiv
  worker: v012
  batch: 2
---

# Two-axis printed thumb saddle substitute

Organism: Homo sapiens (trapeziometacarpal CMC saddle joint of the thumb).

Structure. A thumb base printed as two separate serial revolute axes (abduction/adduction then flexion/extension) instead of one saddle surface, with a compact parallelogram four-bar standing in for the CMC flexion axis because of room at the base, and an anti-parallelogram coupling the thumb tip joint to the knuckle. ORCA's alternative is to keep four axes and instead set the whole thumb rotated (supinated) out of the palm plane.

Function. Opposition: bringing the thumb tip to every finger tip, which is the human test the sources score with the Kapandji chart and the reason a gripper can pinch as well as wrap.

Mechanism. Two orthogonal printed axes reproduce the saddle's two translational freedoms but not its coupled axial rotation, so the extreme opposition reaches fail; BiDexHand scores 9 of 11 Kapandji positions and names exactly which two it loses (pose 0 near the index root, pose 8 near the little-finger PIP) to the decoupled serial CMC rather than a composite joint. Rotating the thumb's mount, as ORCA does, buys opposability with geometry instead of another axis, and ORCA also gives the thumb a 45/45 deg abduction joint plus a 48/53 deg CMC pair.

Scale: organism 35 to 65 mm; proposed brick 40 to 65 mm.

Other print evidence (not FDM):
- Thumb phalanges, CMC parallelogram four-bar and MCP/IP anti-parallelogram, 3D-printed (process and filament unstated), Weng 2025
- ORCA four-DoF opposable thumb printed as part of a 3D-printed hand, PLA named as the printed structural material without naming the process, Christoph 2025

References:
- BiDexHand: Design and Evaluation of an Open-Source 16-DoF Biomimetic Dexterous Hand (2025), arXiv:2504.14712
- ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic Hand for Uninterrupted Dexterous Task Learning (2025), arXiv:2504.04259
- A Benchmark of Dexterity for Anthropomorphic Robotic Hands (2026), arXiv:2604.09294
- Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction for Robot Learning (2026), arXiv:2603.26660

Notes. OVERLAP: mechanism is already represented by blk_thumb_saddle_cmc_opposition_joint (library root brick `finger_root`), blk_coaxial_direct_driven_thumb_cmc and blk_saddle_thumb_with_cable_crossed. What this card adds is the failure boundary with numbers: which opposition poses a two-axis printed substitute loses, and the ORCA angle table for all four thumb axes, which none of those cards carries - so it reads as a merge candidate rather than a new brick. POMDAR is cited as the abstract-level argument that hand dexterity should be scored as task throughput against taxonomy-derived motions (it is an ETH/SRL benchmark from the ORCA group, with mechanical scaffolding to constrain task motion); abstract only, not a printing reference. Ruka-v2 contributes only the human comparison angles in its Table 2. print_scale_mm sized as a thumb base module that can carry a Dynamixel-class or RM-class servo at the palm edge; confidence capped below the abduction card because the sources give axes and angles but no link dimensions or wall thicknesses.
