---
id: blk_dorsal_fingertip_tendon_u_turn
name: Dorsal fingertip tendon U-turn
organism: Homo sapiens (distal phalanx with the finger flexor tendon running to the
  fingertip)
structure: 'On the last segment the guide has two halves: a straight palmar channel
  starting at the joint, then a U-shaped channel that swings over the dorsal face
  of the fingertip. The cable therefore leaves the segment from above the tip instead
  of from the pad side.'
function: Lets one pull both flex the tip joint and press the fingertip into whatever
  it meets, so the pad rather than the edge takes the contact. For a cleaning end-effector
  this is the difference between sliding over a surface and loading a pad onto it.
mechanism: Because the cable changes direction over the dorsal side of the tip, part
  of its tension pushes the pad normal to the contact surface, which the source states
  maximises the normal component of the fingertip contact force. The wrap keeps the
  cable line close to the joint centre on the palmar half, so the flexion moment is
  not given up to gain the pressing force.
bio_scale_mm:
- 62.8
- 210.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Distal phalanges with the dorsal U-shaped cable channel, 3D printed with the hand,
  process and material not stated (Nikafrooz & Leonessa 2021)
actuation:
- tendon
- servo
parameters:
- name: DIP flexion range (design)
  min: 45
  max: 45
  unit: deg
  note: the segment this route sits on
- name: human functional DIP range
  min: 20
  max: 61
  unit: deg
  note: functional range measured during activities of daily living, quoted for comparison
- name: thumb IP flexion range (design)
  min: 45
  max: 45
  unit: deg
  note: same U-route on the thumb's single interphalangeal segment
- name: guide parts per distal segment
  min: 2
  max: 2
  unit: count
  note: one straight palmar channel plus one dorsal U-turn
- name: U-turn bend radius
  min: null
  max: null
  unit: mm
  note: not reported; keep as large as the tip allows since friction grows with curvature
- name: normal force gain at tip
  min: null
  max: null
  unit: ratio
  note: claimed qualitatively in the source, never quantified in the fetched text
references:
- doi: 10.3390/robotics10040109
  arxiv: null
  title: A Single-Actuated, Cable-Driven, and Self-Contained Robotic Hand Designed
    for Adaptive Grasps
  year: 2021
  resolved: true
tags:
- wipe
- scrape
- grasp
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'OVERLAP with blk_flexor_tendon_sheath_and_insertion_anchor and with the fingertip
  pad bricks pad_plain and blk_human_fingertip_scoop_under_wedge; the new content
  is a route, not a surface, and it is the cheapest way to get a controlled pressing
  force out of a single tendon for a wiping or scraping pad. Kept separate from the
  palmar-channel card because it converts pull direction into normal load rather than
  reducing friction. bio_scale_mm is again the whole-hand envelope the source reports;
  no fingertip-only dimension is given. print_scale_mm 15-45 mm is a distal segment
  with the tip groove, sized so the U-turn curvature stays shallow. DOUBT: the normal-force
  benefit is asserted without a number, so bench-test tendon tension against tip normal
  force before templating.'
provenance:
  query: Dynamixel tendon-driven robotic hand
  seed: v042
  source: openalex
  worker: v042
  batch: 2
---

# Dorsal fingertip tendon U-turn

Organism: Homo sapiens (distal phalanx with the finger flexor tendon running to the fingertip).

Structure. On the last segment the guide has two halves: a straight palmar channel starting at the joint, then a U-shaped channel that swings over the dorsal face of the fingertip. The cable therefore leaves the segment from above the tip instead of from the pad side.

Function. Lets one pull both flex the tip joint and press the fingertip into whatever it meets, so the pad rather than the edge takes the contact. For a cleaning end-effector this is the difference between sliding over a surface and loading a pad onto it.

Mechanism. Because the cable changes direction over the dorsal side of the tip, part of its tension pushes the pad normal to the contact surface, which the source states maximises the normal component of the fingertip contact force. The wrap keeps the cable line close to the joint centre on the palmar half, so the flexion moment is not given up to gain the pressing force.

Scale: organism 62.8 to 210 mm; proposed brick 15 to 45 mm.

Other print evidence (not FDM):
- Distal phalanges with the dorsal U-shaped cable channel, 3D printed with the hand, process and material not stated (Nikafrooz & Leonessa 2021)

References:
- A Single-Actuated, Cable-Driven, and Self-Contained Robotic Hand Designed for Adaptive Grasps (2021), doi:10.3390/robotics10040109

Notes. OVERLAP with blk_flexor_tendon_sheath_and_insertion_anchor and with the fingertip pad bricks pad_plain and blk_human_fingertip_scoop_under_wedge; the new content is a route, not a surface, and it is the cheapest way to get a controlled pressing force out of a single tendon for a wiping or scraping pad. Kept separate from the palmar-channel card because it converts pull direction into normal load rather than reducing friction. bio_scale_mm is again the whole-hand envelope the source reports; no fingertip-only dimension is given. print_scale_mm 15-45 mm is a distal segment with the tip groove, sized so the U-turn curvature stays shallow. DOUBT: the normal-force benefit is asserted without a number, so bench-test tendon tension against tip normal force before templating.
