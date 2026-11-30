---
id: blk_neck_pose_stabilizes_impact_rotation
name: Neck pose stabilizes impact rotation
organism: Picidae (woodpeckers), with a human cervical-spine linkage model
structure: The head is modelled as the end effector of a short rigid linkage - two
  pivots standing for the cervical spine - with passive torque elements for muscle,
  ligament and tendon, and the same construction applied to a woodpecker places its
  head in a compact configuration relative to the linkage.
function: It decides how much the head rotates when something hits it, which for the
  animal is the difference between an intentional repetitive impact and a brain injury,
  and it is why woodpeckers are postulated to see relatively minimal head rotation
  during pecking.
mechanism: 'The effective inertia the joint sees depends on pose, so aligning the
  impact line with the linkage shortens the moment arm: changes in cervical position
  of under 5 degrees altered peak rotational head acceleration by over 100 percent,
  while going from relaxed to tensed soft tissue moved the same peak by less than
  30 percent. Geometry therefore dominates damping. A printed mount copies this as
  a fixed small tilt and offset that puts the tool tip near the wrist''s rotation
  axis, so scraping blows load the joint in-plane instead of spinning the end effector.'
bio_scale_mm:
- 20.0
- 130.0
print_scale_mm:
- 25.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
- host_jaw
parameters:
- name: mount tilt offset before contact
  min: 0
  max: 5
  unit: deg
  note: pose changes under 5 deg shifted peak rotational head acceleration by more
    than 100 percent (Fanton 2018)
- name: number of rigid links in the mount
  min: 2
  max: 4
  unit: count
  note: two-pivot rigid-linkage cervical model (Fanton 2018)
- name: tool tip offset ahead of the joint axis
  min: 2
  max: 15
  unit: mm
  note: shortening this arm is the woodpecker strategy inferred in the abstract; the
    bounds are printed proposals
- name: link length from tool to wrist axis
  min: 15
  max: 60
  unit: mm
  note: printed proposal for a scraping or wiping head
- name: passive torque authority, relaxed to tensed analogue
  min: 0
  max: 30
  unit: '%'
  note: soft-tissue tuning changed peak rotation by less than 30 percent, so an elastic
    mount is a secondary lever after pose (Fanton 2018)
references:
- doi: 10.1109/tbme.2018.2866147
  arxiv: null
  title: Dependency of Head Impact Rotation on Head-Neck Positioning and Soft Tissue
    Forces
  year: 2018
  resolved: true
tags:
- scrape
- wipe
- stiffen
confidence: 0.55
status: verified
restricted: false
notes: 'Abstract-only card - this hit shipped no text_file - and it is the least direct
  of the set: the mechanism is a modelling result about a human cervical linkage plus
  a postulated woodpecker configuration, not an anatomy description, and no robotic
  or printed version is reported. Included because it is the one result in the seed
  that reads as a mount design rule: set the wrist''s angular offset and tool standoff
  rather than adding damping, which is directly relevant to scraping and wiping concave
  surfaces where impact loads dominate. Overlaps no existing brick; a candidate partner
  is ''return_strip'' or ''iso50'' as the shim that carries the offset angle. bio_scale_mm
  [20,130] spans an inferred woodpecker head-neck unit to the human cervical linkage
  and is not source-reported; print_scale_mm is the offset mount plus short link envelope.
  Only the degree and percent figures are quantitative from the abstract, and all
  mm bounds are proposals.'
provenance:
  query: bird neck vertebrae stabilization head
  seed: s160
  source: openalex
  worker: s160
  batch: 1
---

# Neck pose stabilizes impact rotation

Organism: Picidae (woodpeckers), with a human cervical-spine linkage model.

Structure. The head is modelled as the end effector of a short rigid linkage - two pivots standing for the cervical spine - with passive torque elements for muscle, ligament and tendon, and the same construction applied to a woodpecker places its head in a compact configuration relative to the linkage.

Function. It decides how much the head rotates when something hits it, which for the animal is the difference between an intentional repetitive impact and a brain injury, and it is why woodpeckers are postulated to see relatively minimal head rotation during pecking.

Mechanism. The effective inertia the joint sees depends on pose, so aligning the impact line with the linkage shortens the moment arm: changes in cervical position of under 5 degrees altered peak rotational head acceleration by over 100 percent, while going from relaxed to tensed soft tissue moved the same peak by less than 30 percent. Geometry therefore dominates damping. A printed mount copies this as a fixed small tilt and offset that puts the tool tip near the wrist's rotation axis, so scraping blows load the joint in-plane instead of spinning the end effector.

Scale: organism 20 to 130 mm; proposed brick 25 to 70 mm.

References:
- Dependency of Head Impact Rotation on Head-Neck Positioning and Soft Tissue Forces (2018), doi:10.1109/tbme.2018.2866147

Notes. Abstract-only card - this hit shipped no text_file - and it is the least direct of the set: the mechanism is a modelling result about a human cervical linkage plus a postulated woodpecker configuration, not an anatomy description, and no robotic or printed version is reported. Included because it is the one result in the seed that reads as a mount design rule: set the wrist's angular offset and tool standoff rather than adding damping, which is directly relevant to scraping and wiping concave surfaces where impact loads dominate. Overlaps no existing brick; a candidate partner is 'return_strip' or 'iso50' as the shim that carries the offset angle. bio_scale_mm [20,130] spans an inferred woodpecker head-neck unit to the human cervical linkage and is not source-reported; print_scale_mm is the offset mount plus short link envelope. Only the degree and percent figures are quantitative from the abstract, and all mm bounds are proposals.
