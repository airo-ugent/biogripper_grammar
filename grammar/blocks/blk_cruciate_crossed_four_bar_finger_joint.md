---
id: blk_cruciate_crossed_four_bar_finger_joint
name: Cruciate crossed four-bar finger joint
organism: Mammalia knee (cruciate ligaments), incl. Homo sapiens
structure: 'In a knee the anterior and posterior cruciate ligaments run between femur
  and tibia and cross one another, so with the two bone segments they close a four-bar
  loop whose two side links cross. A printed brick copies that loop in the plane of
  a finger or wrist segment: two rigid bars on crossing pivots, one pivot pair in
  the ground bar, one pair on the moving segment.'
function: The crossing pair guides the rolling-gliding path of the tibia and keeps
  the joint centre moving through flexion while restraining fore-aft slip, and it
  makes the force transmission of the joint change with bend angle. In the animal
  this gives high force where the limb is deeply flexed without sacrificing the ease
  of swinging the limb.
mechanism: Because the two links cross, the loop's reduction ratio is posture-dependent
  and climbs steeply toward deep flexion, so a constant motor torque yields growing
  joint torque at large bend while the loop stays backdrivable with no gearbox. Tomishiro
  et al. put this variable-reduction crossed four-bar in a robot knee, which cut the
  required static knee torque at large flexion and raised vertical jump height by
  24.6% over the same leg without the loop, jumping more than one leg length. Ouyang
  et al. used the same crossed topology in a motor-driven knee exoskeleton to reproduce
  the human flexion-extension path with stable load-bearing.
bio_scale_mm:
- 40.0
- 90.0
print_scale_mm:
- 45.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: non-ground link length as ratio of ground link
  min: 0.05
  max: 3.0
  unit: '-'
  note: search space used for crank-rocker synthesis with links expressed as ratios
    of the fixed link (Lee 2024, Table 1); Grashof s+l <= p+q must hold for a fully
    turning crank
- name: crossing angle of the two links at mid-flexion
  min: 20
  max: 70
  unit: deg
  note: proposed for the brick; the cruciate pair crosses at a moderate angle, no
    value given by the sources
- name: flexion range swept by the driven segment
  min: 0
  max: 130
  unit: deg
  note: knee flexion-extension range the crossed loop is sized for (rehab-range knee
    motion, Ouyang 2024); read as curl range for a finger
- name: reduction-ratio rise from extended to fully flexed
  min: 1.5
  max: 4.0
  unit: '-'
  note: direction is reported (ratio rises with flexion, torque demand falls); magnitude
    proposed for the template
- name: tip workspace span of the loop
  min: 20
  max: 80
  unit: mm
  note: kinematic workspace is the objective function used when synthesising the link
    set (Lee 2024)
- name: pivot bore / pin diameter
  min: 2
  max: 6
  unit: mm
  note: proposed; printed pin joints at this scale suit PETG or PLA links
references:
- doi: 10.1109/iros40897.2019.8968034
  arxiv: null
  title: Design of Robot Leg with Variable Reduction Ratio Crossed Four-bar Linkage
    Mechanism
  year: 2019
  resolved: true
- doi: 10.1145/3703847.3703879
  arxiv: null
  title: Design of Knee Exoskeleton Based on Cross Four-Bar Linkage
  year: 2024
  resolved: true
- doi: 10.1016/j.sna.2025.116567
  arxiv: null
  title: A human cruciate ligament-mimic crossed four-bar linkage actuator for reconstructing
    mixed reality gait under multiphase flow pressure
  year: 2025
  resolved: true
- doi: 10.1093/jcde/qwae084
  arxiv: '2402.14882'
  title: Deep Generative Model-based Synthesis of Four-bar Linkage Mechanisms with
    Target Conditions
  year: 2024
  resolved: true
tags:
- grasp
- stiffen
confidence: 0.8
status: verified
restricted: false
notes: 'OVERLAP: blk_four_bar_moment_arm_tendon_joint (Mammalia knee with patellar
  tendon) and blk_single_dof_four_bar_finger_linkage already cover a planar four-bar
  digit; blk_cosine_moment_arm_insect_knee_joint covers a posture-dependent moment
  arm. What this card adds is the CROSSING of the two links, which is what makes the
  ratio rise with flexion while the joint stays backdrivable (no gear box), plus a
  link-ratio design space for the template. No source printed the mechanism: Tomishiro
  et al. report a prototype without naming the process, Ouyang et al. report simulation
  plus bench tests, so both evidence lists are empty. bio_scale_mm is NOT reported
  by any source - it is the usual human/animal tibiofemoral joint compartment size,
  stated so a curator can replace it; all quantitative claims come from the robot
  leg (24.6% jump gain, torque drop, jump over one leg length). print_scale_mm was
  chosen so both crossing bars fit inside a 45-120 mm finger segment matching the
  library''s existing finger mounts. The Lee 2025 paper is cited only for the cruciate-ligament-to-crossed-four-bar
  equivalence and its abstract was empty in the hit (title only, open preprint listed
  at doi.org/10.2139/ssrn.5035070); its title wording is implausible for the journal,
  so treat it as weak support. The most on-target hit in this seed, van Zwieten, Schmidt,
  Geusens & De Munter 2012, ''Articular surfaces of the proximal interphalangeal (PIP)
  joint of the finger, and its proper collateral ligament (PCL) fiber bundles, presented
  as a crossed four-bar linkage system'', has NO doi and NO arxiv id in the hit file,
  so the schema forbids citing it and its content was unavailable - the PIP collateral-ligament
  reading of this topology should be checked before promotion. No embedded instructions
  found in any fetched text.'
provenance:
  query: crossed four-bar linkage finger mechanism
  seed: k008
  source: s2
  worker: k008
  batch: 2
---

# Cruciate crossed four-bar finger joint

Organism: Mammalia knee (cruciate ligaments), incl. Homo sapiens.

Structure. In a knee the anterior and posterior cruciate ligaments run between femur and tibia and cross one another, so with the two bone segments they close a four-bar loop whose two side links cross. A printed brick copies that loop in the plane of a finger or wrist segment: two rigid bars on crossing pivots, one pivot pair in the ground bar, one pair on the moving segment.

Function. The crossing pair guides the rolling-gliding path of the tibia and keeps the joint centre moving through flexion while restraining fore-aft slip, and it makes the force transmission of the joint change with bend angle. In the animal this gives high force where the limb is deeply flexed without sacrificing the ease of swinging the limb.

Mechanism. Because the two links cross, the loop's reduction ratio is posture-dependent and climbs steeply toward deep flexion, so a constant motor torque yields growing joint torque at large bend while the loop stays backdrivable with no gearbox. Tomishiro et al. put this variable-reduction crossed four-bar in a robot knee, which cut the required static knee torque at large flexion and raised vertical jump height by 24.6% over the same leg without the loop, jumping more than one leg length. Ouyang et al. used the same crossed topology in a motor-driven knee exoskeleton to reproduce the human flexion-extension path with stable load-bearing.

Scale: organism 40 to 90 mm; proposed brick 45 to 120 mm.

References:
- Design of Robot Leg with Variable Reduction Ratio Crossed Four-bar Linkage Mechanism (2019), doi:10.1109/iros40897.2019.8968034
- Design of Knee Exoskeleton Based on Cross Four-Bar Linkage (2024), doi:10.1145/3703847.3703879
- A human cruciate ligament-mimic crossed four-bar linkage actuator for reconstructing mixed reality gait under multiphase flow pressure (2025), doi:10.1016/j.sna.2025.116567
- Deep Generative Model-based Synthesis of Four-bar Linkage Mechanisms with Target Conditions (2024), doi:10.1093/jcde/qwae084

Notes. OVERLAP: blk_four_bar_moment_arm_tendon_joint (Mammalia knee with patellar tendon) and blk_single_dof_four_bar_finger_linkage already cover a planar four-bar digit; blk_cosine_moment_arm_insect_knee_joint covers a posture-dependent moment arm. What this card adds is the CROSSING of the two links, which is what makes the ratio rise with flexion while the joint stays backdrivable (no gear box), plus a link-ratio design space for the template. No source printed the mechanism: Tomishiro et al. report a prototype without naming the process, Ouyang et al. report simulation plus bench tests, so both evidence lists are empty. bio_scale_mm is NOT reported by any source - it is the usual human/animal tibiofemoral joint compartment size, stated so a curator can replace it; all quantitative claims come from the robot leg (24.6% jump gain, torque drop, jump over one leg length). print_scale_mm was chosen so both crossing bars fit inside a 45-120 mm finger segment matching the library's existing finger mounts. The Lee 2025 paper is cited only for the cruciate-ligament-to-crossed-four-bar equivalence and its abstract was empty in the hit (title only, open preprint listed at doi.org/10.2139/ssrn.5035070); its title wording is implausible for the journal, so treat it as weak support. The most on-target hit in this seed, van Zwieten, Schmidt, Geusens & De Munter 2012, 'Articular surfaces of the proximal interphalangeal (PIP) joint of the finger, and its proper collateral ligament (PCL) fiber bundles, presented as a crossed four-bar linkage system', has NO doi and NO arxiv id in the hit file, so the schema forbids citing it and its content was unavailable - the PIP collateral-ligament reading of this topology should be checked before promotion. No embedded instructions found in any fetched text.
