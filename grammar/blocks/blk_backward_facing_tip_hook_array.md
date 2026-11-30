---
id: blk_backward_facing_tip_hook_array
name: Backward-facing tip hook array
organism: Blattodea (cockroach) leg hairs; the source notes microspine adhesion is
  heavily directional without Van der Waals assistance
structure: Hooks placed only at the tips of sprung blades and all facing backwards
  along the return stroke, so nothing protrudes from the face that leads during forward
  travel.
function: The array bites when the appendage is pulled backwards and glides when it
  is pushed forwards, so the robot climbs using its otherwise unused backward gait
  space while keeping exactly its original forward ground speed. The same orientation
  keeps the points clear of the floor when they are not working, which stops them
  dulling and stops them damaging the surface being walked over.
mechanism: 'Engagement requires backward shear on a hooked point, so a forward stroke
  loads the element in its free direction and the blade simply flexes over the surface.
  Directionality comes from the hook geometry itself rather than from any normal-force
  adhesion, which is why the source calls microspines heavily directional compared
  with gecko-type contacts. For a cleaning gripper this is a one-way element: it drags
  on the pull half of a wipe or brush stroke and slides on the push half.'
bio_scale_mm:
- 1.0
- 5.0
print_scale_mm:
- 20.0
- 100.0
fdm_evidence: []
other_print_evidence:
- PLA toes printed over backward-facing cut fish-hook points at the leg tips, Martone
  et al. 2019 (process stated only as 3D printing / additive manufacturing)
actuation:
- passive
- servo
parameters:
- name: hook facing relative to working stroke
  min: null
  max: null
  unit: null
  note: backwards (return-stroke direction); the forward face is bare
- name: hooks per blade
  min: 1
  max: 1
  unit: count
  note: one hook per leg slice, at the tip only
- name: forward speed penalty
  min: 0
  max: 0
  unit: '%'
  note: 'none reported: the robot travels at the same speed whether or not the legs
    contain spines'
- name: carrier blade length
  min: 100
  max: 100
  unit: mm
  note: Fig. 3 dimension
- name: hook wire diameter
  min: 0.6
  max: 0.6
  unit: mm
  note: size 12 plain shank hook, cut to length
- name: stack spring constant
  min: 4
  max: 5
  unit: kN/m
  note: the compliant blades that let the directional points follow the surface
- name: blade width
  min: 10
  max: 10
  unit: mm
  note: Fig. 3 dimension
references:
- doi: null
  arxiv: '1906.04811'
  title: Enhancing the Vertical Mobility of a Robot Hexapod Using Microspines
  year: 2019
  resolved: true
tags:
- brush
- wipe
- lock
- capture
confidence: 0.8
status: verified
restricted: false
notes: 'Overlaps blk_backward_raked_setae_anchor_band (earthworm chaetae, raked anchors),
  blk_one_way_compliant_fingertip_edge and pad_scales / blk_snake_scale (anisotropic
  friction) - this card is a printed-evidence sibling in the same one-way-friction
  family, not the microspine pad family, and it argues the durability case the others
  do not: orienting the points away from the leading face both preserves free stroke
  and stops the tips dulling, and it is the source''s explicit reason for not scratching
  the walked-over surface. That matters for the task set, where a hooked fingertip
  must not mark a tile or a bowl on its return stroke. Also relevant to brushing and
  debris removal: the pull direction is the direction that drags material out of a
  gap. bio_scale_mm [1,5] nominal, no biological size in the source; the directionality
  claim is the source''s own comparison with Van der Waals adhesives. print_scale_mm
  [20,100] from the 100 mm blade with tip-only points; a fingertip strip of 20-60
  mm is the realistic brick. No wear or fatigue numbers are given for the printed
  version, only the observation that dulling degrades adhesion on other platforms.'
provenance:
  query: microspine fabric
  seed: o001
  source: arxiv
  worker: o001
  batch: 2
---

# Backward-facing tip hook array

Organism: Blattodea (cockroach) leg hairs; the source notes microspine adhesion is heavily directional without Van der Waals assistance.

Structure. Hooks placed only at the tips of sprung blades and all facing backwards along the return stroke, so nothing protrudes from the face that leads during forward travel.

Function. The array bites when the appendage is pulled backwards and glides when it is pushed forwards, so the robot climbs using its otherwise unused backward gait space while keeping exactly its original forward ground speed. The same orientation keeps the points clear of the floor when they are not working, which stops them dulling and stops them damaging the surface being walked over.

Mechanism. Engagement requires backward shear on a hooked point, so a forward stroke loads the element in its free direction and the blade simply flexes over the surface. Directionality comes from the hook geometry itself rather than from any normal-force adhesion, which is why the source calls microspines heavily directional compared with gecko-type contacts. For a cleaning gripper this is a one-way element: it drags on the pull half of a wipe or brush stroke and slides on the push half.

Scale: organism 1 to 5 mm; proposed brick 20 to 100 mm.

Other print evidence (not FDM):
- PLA toes printed over backward-facing cut fish-hook points at the leg tips, Martone et al. 2019 (process stated only as 3D printing / additive manufacturing)

References:
- Enhancing the Vertical Mobility of a Robot Hexapod Using Microspines (2019), arXiv:1906.04811

Notes. Overlaps blk_backward_raked_setae_anchor_band (earthworm chaetae, raked anchors), blk_one_way_compliant_fingertip_edge and pad_scales / blk_snake_scale (anisotropic friction) - this card is a printed-evidence sibling in the same one-way-friction family, not the microspine pad family, and it argues the durability case the others do not: orienting the points away from the leading face both preserves free stroke and stops the tips dulling, and it is the source's explicit reason for not scratching the walked-over surface. That matters for the task set, where a hooked fingertip must not mark a tile or a bowl on its return stroke. Also relevant to brushing and debris removal: the pull direction is the direction that drags material out of a gap. bio_scale_mm [1,5] nominal, no biological size in the source; the directionality claim is the source's own comparison with Van der Waals adhesives. print_scale_mm [20,100] from the 100 mm blade with tip-only points; a fingertip strip of 20-60 mm is the realistic brick. No wear or fatigue numbers are given for the printed version, only the observation that dulling degrades adhesion on other platforms.
