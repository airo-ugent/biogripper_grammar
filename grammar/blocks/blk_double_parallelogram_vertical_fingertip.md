---
id: blk_double_parallelogram_vertical_fingertip
name: Double parallelogram vertical fingertip mount
organism: none surveyed (engineered parallelogram; the nearest biological analogue
  is a flat two-finger pulp pinch that meets an object along a line)
structure: Two parallelogram loops built on an auxiliary base behind the output rocker,
  one side of each loop being a parallel link that also carries a triangular stopper
  block and a tension spring. The distal phalanx is fixed to the far end of the parallel
  link.
function: Holds the fingertip face exactly vertical and parallel to the base through
  the whole stroke, so a pinch pair touches the object along a line rather than at
  a point, which is what keeps a card, a thin sheet or a wiping pad from rotating
  out of the grip. It also guarantees a stable reset pose when the drive is released.
mechanism: In a parallelogram the opposite links rotate equally and in opposite senses,
  so the tracing link undergoes pure translation and its orientation never changes;
  the doubled loop keeps that parallel relationship valid over the long travel of
  the rod and shares the out-of-plane load. The stopper shoulder and tension spring
  press the parallel link back to vertical, so the line-contact pose needs no sensing
  and no control to be restored.
bio_scale_mm:
- 55.0
- 130.0
print_scale_mm:
- 50.0
- 110.0
fdm_evidence:
- Hockens-A Hand fingers - parallelogram links, parallel link 4, triangular stopper
  blocks and phalanges - PLA printed on a Bamboo Lab A1 or P1S filament printer, Guo
  Wang Zhang 2025
other_print_evidence: []
actuation:
- passive
- servo
- host_jaw
parameters:
- name: parallelogram_loops
  min: 1
  max: 2
  unit: count
  note: the design uses two loops so parallel link 4 stays parallel to the base over
    full rod travel
- name: distal_phalange_length
  min: 55.0
  max: 55.0
  unit: mm
  note: segment mounted on the tracing link; its face is the line-contact land
- name: vertical_travel
  min: 0.0
  max: 87.0
  unit: mm
  note: measured lifting height of the printed prototype
- name: stopper_gap_idle_stroke
  min: 0.0
  max: 16.0
  unit: mm
  note: free travel before the stopper meets the trigger surface; also the reset gap
- name: pin_bore_diameter
  min: 3.0
  max: 4.0
  unit: mm
  note: 4 mm is the only shaft the source gives; the other bores are proposed for
    a PLA or PETG print
- name: reset_spring_preload
  min: null
  max: null
  unit: N
  note: tension spring holds the tip against its stopper; the source states the spring
    but no force or rate
- name: link_cross_section
  min: 3.0
  max: 6.0
  unit: mm
  note: proposed; parallelogram links are lightly loaded and mostly guiding
- name: line_contact_width
  min: null
  max: null
  unit: mm
  note: the source claims line contact at the fingertip but never dimensions the land;
    a template should vary it from a knife edge to a full pad face
references:
- doi: null
  arxiv: '2510.13535'
  title: A Novel Robot Hand with Hoeckens Linkages and Soft Phalanges for Scooping
    and Self-Adaptive Grasping in Environmental Constraints
  year: 2025
  resolved: true
tags:
- grasp
- conform
- wipe
- capture
confidence: 0.85
status: parked
restricted: false
notes: 'New brick: the library has no element that holds a tip''s orientation through
  a translating stroke - dxl_joint and finger_root both rotate, and rolling_contact
  preserves a contact normal by a different route, rolling rather than parallelogram
  translation. It is the orientation half of blk_peaucellier_straight_line_pinch_joint,
  separated so a template can pair a parallelogram with any straight-line generator
  or with a plain hinge. Also reads as a compliant fingertip mount for a cloth pad:
  the face stays normal to a flat tile through the stroke, which is the wiping case.
  print_scale_mm [50,110] from the printed PLA prototype (55 mm phalanx on the tracing
  link, 87 mm travel); bio_scale_mm [55,130] is a proposed footprint since no organism
  sits behind it. Confidence is high because a four-bar parallelogram in PLA or PETG
  with pin joints is the easiest thing in this paper to print, and the source printed
  exactly that. Line-contact width and spring preload are deliberately null, not reported.
  No embedded instruction found in the fetched text.'
provenance:
  query: Hoeckens linkages scooping
  seed: f03
  source: arxiv
  worker: f03
  batch: 2
---

# Double parallelogram vertical fingertip mount

Organism: none surveyed (engineered parallelogram; the nearest biological analogue is a flat two-finger pulp pinch that meets an object along a line).

Structure. Two parallelogram loops built on an auxiliary base behind the output rocker, one side of each loop being a parallel link that also carries a triangular stopper block and a tension spring. The distal phalanx is fixed to the far end of the parallel link.

Function. Holds the fingertip face exactly vertical and parallel to the base through the whole stroke, so a pinch pair touches the object along a line rather than at a point, which is what keeps a card, a thin sheet or a wiping pad from rotating out of the grip. It also guarantees a stable reset pose when the drive is released.

Mechanism. In a parallelogram the opposite links rotate equally and in opposite senses, so the tracing link undergoes pure translation and its orientation never changes; the doubled loop keeps that parallel relationship valid over the long travel of the rod and shares the out-of-plane load. The stopper shoulder and tension spring press the parallel link back to vertical, so the line-contact pose needs no sensing and no control to be restored.

Scale: organism 55 to 130 mm; proposed brick 50 to 110 mm.

FDM evidence:
- Hockens-A Hand fingers - parallelogram links, parallel link 4, triangular stopper blocks and phalanges - PLA printed on a Bamboo Lab A1 or P1S filament printer, Guo Wang Zhang 2025

References:
- A Novel Robot Hand with Hoeckens Linkages and Soft Phalanges for Scooping and Self-Adaptive Grasping in Environmental Constraints (2025), arXiv:2510.13535

Notes. New brick: the library has no element that holds a tip's orientation through a translating stroke - dxl_joint and finger_root both rotate, and rolling_contact preserves a contact normal by a different route, rolling rather than parallelogram translation. It is the orientation half of blk_peaucellier_straight_line_pinch_joint, separated so a template can pair a parallelogram with any straight-line generator or with a plain hinge. Also reads as a compliant fingertip mount for a cloth pad: the face stays normal to a flat tile through the stroke, which is the wiping case. print_scale_mm [50,110] from the printed PLA prototype (55 mm phalanx on the tracing link, 87 mm travel); bio_scale_mm [55,130] is a proposed footprint since no organism sits behind it. Confidence is high because a four-bar parallelogram in PLA or PETG with pin joints is the easiest thing in this paper to print, and the source printed exactly that. Line-contact width and spring preload are deliberately null, not reported. No embedded instruction found in the fetched text.
