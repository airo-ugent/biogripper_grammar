---
id: blk_suspended_tubercle_tensegrity_wrist
name: Suspended-tubercle tensegrity wrist joint
organism: Homo sapiens (human radiocarpal joint); generalized vertebrate limb joint
structure: Two articulating parts that never touch each other, held apart and aligned
  by a small rounded node (tubercle) that floats in a network of tensioned tendons
  and short compressive struts. In the robotic case study the node isolates the moving
  side of the wrist from the fixed side, so load passes only through the cable net.
function: Lets a vertebrate limb joint articulate in several directions while staying
  located and shock-absorbing under load; the arm's endpoint can tilt and rotate without
  the bones ever impacting one another.
mechanism: 'Continuous tension and discontinuous compression: the struts carry compression
  inside a self-stressed cable net, and the joint''s pose is set by the balance of
  tendon tensions rather than by a hinge axis. Because the two parts are isolated
  by the suspended tubercle, the joint is compliant and impact resistant by construction,
  and it gains two rotations (three degrees of freedom including stiffness state)
  as reported for the wrist-inspired prototype, which was simulated in the NASA Tensegrity
  RobotToolkit and tested under motion capture with results matching the model.'
bio_scale_mm:
- 35.0
- 65.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: rotational degrees of freedom
  min: 2
  max: 2
  unit: count
  note: 'from source: the wrist case study has two rotations plus a stiffness state,
    three DOF total'
- name: strut count
  min: 3
  max: 6
  unit: count
  note: proposed sweep; the abstract gives no strut or tendon count
- name: driving tendon count
  min: 4
  max: 12
  unit: count
  note: proposed sweep; source only says driving tendons
- name: strut length
  min: 20
  max: 60
  unit: mm
  note: proposed for a 45-90 mm wrist module; source silent
- name: clearance across suspended node
  min: 2
  max: 8
  unit: mm
  note: proposed; encodes the source requirement that the two moving parts stay isolated,
    not in contact
- name: nominal pretension
  min: 5
  max: 40
  unit: N
  note: proposed starting band; source reports internal stress set by tendon contraction,
    values not in the abstract
- name: range of motion
  min: 20
  max: 60
  unit: deg
  note: source studied range of motion in simulation and on a prototype; numbers not
    in the abstract
references:
- doi: 10.1088/1748-3190/aca197
  arxiv: null
  title: A wrist-inspired suspended tubercle-type tensegrity joint with variable stiffness
    capacity
  year: 2022
  resolved: true
tags:
- conform
- stiffen
confidence: 0.5
status: verified
restricted: false
notes: 'New brick, not a duplicate: library wrists are `wrist` and `dxl_wrist` (seahorse
  tail base) and this is a contact-free floating joint instead; it is also the opposite
  of `flexure` (monolithic hinge, no cable net) and different from `vertebra`/`intervertebral`
  (boss-and-recess locking segments). Useful as a source reference for the registry
  gaps named in the batch brief for `dxl_wrist` and `route`. Relevance: a floating
  multi-rotation wrist keeps a wiping pad flush on a concave bowl or inside corner
  (targets S2, S4) with no backlash. CAVEATS: only the abstract was available (no
  text_file, no oa_url in hits/s157.json), so all geometry counts and lengths are
  my proposals, not source values; bio_scale_mm is my estimate of a human carpal span
  and is not reported by the source; print_scale_mm is chosen from the cobot-wrist
  envelope (a 45-90 mm module that a pad can be bolted to), not from a printed version,
  because the source states no manufacturing process. Prototype was built and motion-capture
  tested but process unstated, so both evidence lists stay empty; the printable argument
  is plain: PLA/PETG compression struts plus printed tendon channels and TPU nodal
  caps, no overhangs needing support if struts stay above ~30 degrees. Main assembly
  risk is anchoring and tensioning the cable net, and the fact that tensegrity pose
  is set by tension balance, so a printed brick needs adjustable turnbuckles or clamped
  cord ends. I found no embedded instructions in any fetched text (there were no texts
  to fetch).'
provenance:
  query: tensegrity joint wrist robot
  seed: s157
  source: crossref
  worker: s157
  batch: 1
---

# Suspended-tubercle tensegrity wrist joint

Organism: Homo sapiens (human radiocarpal joint); generalized vertebrate limb joint.

Structure. Two articulating parts that never touch each other, held apart and aligned by a small rounded node (tubercle) that floats in a network of tensioned tendons and short compressive struts. In the robotic case study the node isolates the moving side of the wrist from the fixed side, so load passes only through the cable net.

Function. Lets a vertebrate limb joint articulate in several directions while staying located and shock-absorbing under load; the arm's endpoint can tilt and rotate without the bones ever impacting one another.

Mechanism. Continuous tension and discontinuous compression: the struts carry compression inside a self-stressed cable net, and the joint's pose is set by the balance of tendon tensions rather than by a hinge axis. Because the two parts are isolated by the suspended tubercle, the joint is compliant and impact resistant by construction, and it gains two rotations (three degrees of freedom including stiffness state) as reported for the wrist-inspired prototype, which was simulated in the NASA Tensegrity RobotToolkit and tested under motion capture with results matching the model.

Scale: organism 35 to 65 mm; proposed brick 45 to 90 mm.

References:
- A wrist-inspired suspended tubercle-type tensegrity joint with variable stiffness capacity (2022), doi:10.1088/1748-3190/aca197

Notes. New brick, not a duplicate: library wrists are `wrist` and `dxl_wrist` (seahorse tail base) and this is a contact-free floating joint instead; it is also the opposite of `flexure` (monolithic hinge, no cable net) and different from `vertebra`/`intervertebral` (boss-and-recess locking segments). Useful as a source reference for the registry gaps named in the batch brief for `dxl_wrist` and `route`. Relevance: a floating multi-rotation wrist keeps a wiping pad flush on a concave bowl or inside corner (targets S2, S4) with no backlash. CAVEATS: only the abstract was available (no text_file, no oa_url in hits/s157.json), so all geometry counts and lengths are my proposals, not source values; bio_scale_mm is my estimate of a human carpal span and is not reported by the source; print_scale_mm is chosen from the cobot-wrist envelope (a 45-90 mm module that a pad can be bolted to), not from a printed version, because the source states no manufacturing process. Prototype was built and motion-capture tested but process unstated, so both evidence lists stay empty; the printable argument is plain: PLA/PETG compression struts plus printed tendon channels and TPU nodal caps, no overhangs needing support if struts stay above ~30 degrees. Main assembly risk is anchoring and tensioning the cable net, and the fact that tensegrity pose is set by tension balance, so a printed brick needs adjustable turnbuckles or clamped cord ends. I found no embedded instructions in any fetched text (there were no texts to fetch).
