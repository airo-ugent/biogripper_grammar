---
id: blk_push_fit_elastomer_pin_insertion
name: Push-fit elastomer pin insertion
organism: Mammalia tendon-to-bone insertion (enthesis; my analogue, not named in the
  source)
structure: Every soft part (tendon, flexure joint, finger pad) carries its own moulded-in
  pins that slide into matching slots printed in the hard links, with about 3 mm of
  pin left proud of the hard surface.
function: In an animal an insertion joins a compliant tendon to a stiff skeleton without
  a fastener and spreads the stress over a graded transition. Here it fixes the soft
  elements to the rigid finger and lets each one be swapped out in minutes.
mechanism: The elastomer pin expands inside the hard slot, so interference alone holds
  the assembly with no screws, heat-set inserts or adhesive; a hammer seats it and
  flat-nose pliers pull it out on the proud pin. Keeping the pin about 3 mm proud
  is what makes the joint both fixed and releasable, and it is why the whole gripper
  assembles in under 10 minutes.
bio_scale_mm:
- 3.0
- 30.0
print_scale_mm:
- 3.0
- 30.0
fdm_evidence:
- TPU pins pressed into printed PLA slots for tendons, flexure joints and finger pads,
  TPU + PLA, Zhou & Spiers 2023
- Print-in-place TPU gripper tentacles with belt, phalanges and tendon wires, TPU,
  Georgopoulou et al. 2021 (monolithic alternative to pinned assembly)
other_print_evidence: []
actuation:
- passive
parameters:
- name: Pin protrusion after seating
  min: 3
  max: 3
  unit: mm
  note: by design, so pliers can grip it
- name: Pin/slot material pair
  min: null
  max: null
  unit: null
  note: Shore ~90A-95A TPU pin into PLA slot; no fit clearance reported
- name: Soft parts per two-finger gripper
  min: 10
  max: 10
  unit: parts
  note: TPU tendons, joints, pads; with 9 PLA parts
- name: Print time for all parts
  min: 17.5
  max: 17.5
  unit: h
  note: Prusa i3 MK3S, ~GBP 2.50 of filament
- name: Assembly time
  min: 0
  max: 10
  unit: min
  note: push-fit only; hammer plus pliers
references:
- doi: 10.1109/iros55552.2023.10341385
  arxiv: null
  title: 'InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements
    and Minimal Assembly Time'
  year: 2023
  resolved: true
- doi: 10.3389/frobt.2021.615991
  arxiv: null
  title: Fabrication of a Soft Robotic Gripper With Integrated Strain Sensing Elements
    Using Multi-Material Additive Manufacturing
  year: 2021
  resolved: true
tags:
- lock
- grasp
confidence: 0.8
status: verified
restricted: false
notes: Overlaps blk_flexor_tendon_sheath_and_insertion (human flexor insertion) and
  blk_compliant_tpu_jointless_latch_striker, which is likewise an organism-free card
  kept for its FDM parameters. The enthesis framing is mine, not the paper's; the
  printed device is an interference fit, with no graded stiffness transition, and
  I did not find any measurement of pull-out force. bio_scale_mm is a proxy (proud
  pin length to link width) because no organism size is reported.
provenance:
  query: servo-actuated soft robotic gripper TPU printed
  seed: v045
  source: openalex
  worker: v045
  batch: 2
---

# Push-fit elastomer pin insertion

Organism: Mammalia tendon-to-bone insertion (enthesis; my analogue, not named in the source).

Structure. Every soft part (tendon, flexure joint, finger pad) carries its own moulded-in pins that slide into matching slots printed in the hard links, with about 3 mm of pin left proud of the hard surface.

Function. In an animal an insertion joins a compliant tendon to a stiff skeleton without a fastener and spreads the stress over a graded transition. Here it fixes the soft elements to the rigid finger and lets each one be swapped out in minutes.

Mechanism. The elastomer pin expands inside the hard slot, so interference alone holds the assembly with no screws, heat-set inserts or adhesive; a hammer seats it and flat-nose pliers pull it out on the proud pin. Keeping the pin about 3 mm proud is what makes the joint both fixed and releasable, and it is why the whole gripper assembles in under 10 minutes.

Scale: organism 3 to 30 mm; proposed brick 3 to 30 mm.

FDM evidence:
- TPU pins pressed into printed PLA slots for tendons, flexure joints and finger pads, TPU + PLA, Zhou & Spiers 2023
- Print-in-place TPU gripper tentacles with belt, phalanges and tendon wires, TPU, Georgopoulou et al. 2021 (monolithic alternative to pinned assembly)

References:
- InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements and Minimal Assembly Time (2023), doi:10.1109/iros55552.2023.10341385
- Fabrication of a Soft Robotic Gripper With Integrated Strain Sensing Elements Using Multi-Material Additive Manufacturing (2021), doi:10.3389/frobt.2021.615991

Notes. Overlaps blk_flexor_tendon_sheath_and_insertion (human flexor insertion) and blk_compliant_tpu_jointless_latch_striker, which is likewise an organism-free card kept for its FDM parameters. The enthesis framing is mine, not the paper's; the printed device is an interference fit, with no graded stiffness transition, and I did not find any measurement of pull-out force. bio_scale_mm is a proxy (proud pin length to link width) because no organism size is reported.
