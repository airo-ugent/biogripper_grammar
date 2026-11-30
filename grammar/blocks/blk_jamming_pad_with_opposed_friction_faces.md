---
id: blk_jamming_pad_with_opposed_friction_faces
name: Jamming pad with opposed friction faces
organism: None reported (jamming-layer joint with a low-friction and a high-friction
  face, built for a biomimetic five-fingered hand)
structure: A finger joint made of a sealed plastic bag holding jamming layers, with
  a low-friction surface on one side of the pad and a high-friction surface on the
  other, so the joint can present either face to the object by rolling the finger
  over.
function: 'It gives the hand a stiffness-and-grip dial in one element: soft and grippy
  when it must conform and hold, stiff and slippery when it must push, slide or release,
  which is what let the five-finger hand rotate a bottle in place without ever opening
  its grip.'
mechanism: Positive pressure inside the bag packs the layers together, and the authors
  report a 22.35% stiffness increase at only 10 kPa under a 200 g load, so a small
  pressure swings the joint from limp to load-bearing. Because the two faces differ
  in friction, the same inflation also changes how the contact shear behaves, with
  a maximum 46.51% variation in friction force at 40 kPa. Switching face plus switching
  jamming state therefore separates dragging an object from sliding past it, in place.
bio_scale_mm:
- 20.0
- 40.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
parameters:
- name: jamming pressure
  min: 0
  max: 40
  unit: kPa
  note: 10 kPa already gave the reported stiffness step; 40 kPa gave the peak friction
    swing
- name: stiffness increase at 10 kPa under 200 g
  min: 22.35
  max: 22.35
  unit: '%'
  note: single reported measurement
- name: maximum friction force variation
  min: 46.51
  max: 46.51
  unit: '%'
  note: at 40 kPa positive pressure
- name: test load on the joint
  min: 200
  max: 200
  unit: g
  note: load used for the stiffness measurement
- name: face pairing (high-friction / low-friction)
  min: 1
  max: 2
  unit: faces
  note: two faces per joint; a printed TPU version could swap the high-friction face
    for a taped or moulded grip patch
references:
- doi: 10.1108/ir-12-2024-0559
  arxiv: null
  title: Biomimetic soft hand combined with variable stiffness and friction
  year: 2025
  resolved: true
tags:
- wipe
- clean
- stiffen
- conform
- lock
- grasp
confidence: 0.45
status: verified
restricted: false
notes: 'Abstract-only card, and the most task-relevant one in this seed: for the cloth-holding
  and wiping classes, a pad that is simultaneously stiff and slippery versus soft
  and grippy is exactly what lets a wipe pad stick to a surface on the return stroke
  and slide on the push stroke, and it is also a way to clamp a cloth without pinching
  it. No printing process or material is stated (a plastic bag and jamming layers),
  so both evidence lists are empty and confidence sits at 0.45; the FDM question is
  whether a printed TPU envelope holds the layer pack airtight at 40 kPa. Overlaps:
  blk_stiffness_switchable_hooked_skin (filefish hook-spines, stiffness switching
  that engages hooks rather than swapping a friction face), blk_vacuum_jammed_interlocked_printed_fabric_palm
  and blk_honeycomb_core_with_jamming_fabric_plies (same layered jamming, one friction
  face), blk_infill_graded_tpu_friction_face (static friction grading, no switching).
  Driven by positive pressure, the opposite sign to the vacuum layer-jamming cards,
  which is worth remembering when the brick library picks a pump.'
provenance:
  query: variable stiffness soft finger mechanical jamming
  seed: j021
  source: openalex
  worker: j021
  batch: 3
---

# Jamming pad with opposed friction faces

Organism: None reported (jamming-layer joint with a low-friction and a high-friction face, built for a biomimetic five-fingered hand).

Structure. A finger joint made of a sealed plastic bag holding jamming layers, with a low-friction surface on one side of the pad and a high-friction surface on the other, so the joint can present either face to the object by rolling the finger over.

Function. It gives the hand a stiffness-and-grip dial in one element: soft and grippy when it must conform and hold, stiff and slippery when it must push, slide or release, which is what let the five-finger hand rotate a bottle in place without ever opening its grip.

Mechanism. Positive pressure inside the bag packs the layers together, and the authors report a 22.35% stiffness increase at only 10 kPa under a 200 g load, so a small pressure swings the joint from limp to load-bearing. Because the two faces differ in friction, the same inflation also changes how the contact shear behaves, with a maximum 46.51% variation in friction force at 40 kPa. Switching face plus switching jamming state therefore separates dragging an object from sliding past it, in place.

Scale: organism 20 to 40 mm; proposed brick 25 to 60 mm.

References:
- Biomimetic soft hand combined with variable stiffness and friction (2025), doi:10.1108/ir-12-2024-0559

Notes. Abstract-only card, and the most task-relevant one in this seed: for the cloth-holding and wiping classes, a pad that is simultaneously stiff and slippery versus soft and grippy is exactly what lets a wipe pad stick to a surface on the return stroke and slide on the push stroke, and it is also a way to clamp a cloth without pinching it. No printing process or material is stated (a plastic bag and jamming layers), so both evidence lists are empty and confidence sits at 0.45; the FDM question is whether a printed TPU envelope holds the layer pack airtight at 40 kPa. Overlaps: blk_stiffness_switchable_hooked_skin (filefish hook-spines, stiffness switching that engages hooks rather than swapping a friction face), blk_vacuum_jammed_interlocked_printed_fabric_palm and blk_honeycomb_core_with_jamming_fabric_plies (same layered jamming, one friction face), blk_infill_graded_tpu_friction_face (static friction grading, no switching). Driven by positive pressure, the opposite sign to the vacuum layer-jamming cards, which is worth remembering when the brick library picks a pump.
