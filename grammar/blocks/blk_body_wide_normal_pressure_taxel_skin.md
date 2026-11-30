---
id: blk_body_wide_normal_pressure_taxel_skin
name: Body-wide normal-pressure taxel skin
organism: none — whole-body tactile skin on the surface of an articulated snake robot
  body (COBRA)
structure: A skin carrying 207 evenly distributed tactile elements that report normal
  pressure only, wrapped over an 11-joint articulated body whose joint modules are
  inter-placed perpendicularly; each joint reads the elements on the two links adjacent
  to it.
function: Tells the robot where and how hard every body segment presses the terrain,
  so contact patterns read as surface roughness and slope, and the local gait can
  be switched to avoid damage or to gain propulsion in a large-scale cave traversal.
mechanism: 'No shear or slip is measured: the whole signal is outward normal pressure,
  yet each gait (helical rolling, lateral rolling, sidewinding, tumbling) leaves a
  distinct pressure pattern along the body. A per-joint selector picks one pre-trained
  gait from a library from the local pattern alone, so decisions stay one-hop and
  the body still coordinates.'
bio_scale_mm:
- 100.0
- 1200.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: taxels_total
  min: 207
  max: 207
  unit: count
  note: virtual elements in the simulator, spread evenly over the body
- name: joints
  min: 11
  max: 11
  unit: count
  note: actuated joint modules of the COBRA body
- name: taxels_per_joint
  min: 18
  max: 19
  unit: count
  note: derived as 207/11, the local readout window per joint decision
- name: sensing_window_links
  min: 2
  max: 2
  unit: count
  note: each joint decides from the tactile readings of two adjacent links
- name: sensing_mode
  min: null
  max: null
  unit: mode
  note: normal pressure only, no shear channel
references:
- doi: null
  arxiv: '2312.03225'
  title: Snake Robot with Tactile Perception Navigates on Large-scale Challenging
    Terrain
  year: 2023
  resolved: true
tags:
- conform
- grasp
confidence: 0.5
status: verified
restricted: false
notes: 'Overlaps pad_pocket (Hall taxel pocket with Halberd header); it restates no
  new mechanical geometry, but contributes a density target (~19 normal-pressure elements
  per joint, read one hop away) and the finding that normal pressure alone is enough
  to classify gait contact patterns, which argues for cheap one-axis pockets over
  shear-sensitive designs. Nothing printed and no forces: the sensors are simulated,
  so both print-evidence lists are empty and bio_scale_mm is my own estimate for the
  trunk of the animal this body mimics. print_scale_mm 15-30 mm is the pad-length
  envelope already used by pad_pocket, and 40 mm covers a strip spanning two links.
  Low confidence only because the mechanism is sensing layout rather than mechanics;
  the printed part (pocketed TPU skin strip) is trivial.'
provenance:
  query: snake robot skin
  seed: c013
  source: arxiv
  worker: c013
  batch: 4
---

# Body-wide normal-pressure taxel skin

Organism: none — whole-body tactile skin on the surface of an articulated snake robot body (COBRA).

Structure. A skin carrying 207 evenly distributed tactile elements that report normal pressure only, wrapped over an 11-joint articulated body whose joint modules are inter-placed perpendicularly; each joint reads the elements on the two links adjacent to it.

Function. Tells the robot where and how hard every body segment presses the terrain, so contact patterns read as surface roughness and slope, and the local gait can be switched to avoid damage or to gain propulsion in a large-scale cave traversal.

Mechanism. No shear or slip is measured: the whole signal is outward normal pressure, yet each gait (helical rolling, lateral rolling, sidewinding, tumbling) leaves a distinct pressure pattern along the body. A per-joint selector picks one pre-trained gait from a library from the local pattern alone, so decisions stay one-hop and the body still coordinates.

Scale: organism 100 to 1200 mm; proposed brick 15 to 40 mm.

References:
- Snake Robot with Tactile Perception Navigates on Large-scale Challenging Terrain (2023), arXiv:2312.03225

Notes. Overlaps pad_pocket (Hall taxel pocket with Halberd header); it restates no new mechanical geometry, but contributes a density target (~19 normal-pressure elements per joint, read one hop away) and the finding that normal pressure alone is enough to classify gait contact patterns, which argues for cheap one-axis pockets over shear-sensitive designs. Nothing printed and no forces: the sensors are simulated, so both print-evidence lists are empty and bio_scale_mm is my own estimate for the trunk of the animal this body mimics. print_scale_mm 15-30 mm is the pad-length envelope already used by pad_pocket, and 40 mm covers a strip spanning two links. Low confidence only because the mechanism is sensing layout rather than mechanics; the printed part (pocketed TPU skin strip) is trivial.
