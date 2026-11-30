---
id: blk_point_line_plane_cloth_oppositional
name: Point-line-plane cloth oppositional grasp
organism: Homo sapiens (human hand prehension, via Iberall's virtual fingers)
structure: 'The hand holds a sheet between opposing virtual fingers: functional contact
  faces, namely a fingertip pulp point, a line of aligned fingertips or a finger ridge,
  and a broad palm plane, that press from opposite directions. Borras et al. carry
  those three contact geometries over to textiles as points (P), lines (L) and planes.'
function: Lets one hand pin a cloth corner, clamp a fold or edge, or press a whole
  patch, deciding how much area and how much torque it transmits into a shapeless
  sheet. Line-to-line grasps transmit clearly more torque than pinches.
mechanism: Cloth conforms to the gripper geometry, so the shape of the contact patch
  rather than the shape of the object defines the grasp. A point grasp pins a small
  patch and lets the rest pivot; two opposing lines nip a fold along a length and
  can drag or twist it; a plane presses a patch against a counter-face and can slide
  over it. In the review, grippers redesigned from short line contacts to longer ones
  transmitted torque better and cut learning time.
bio_scale_mm:
- 10.0
- 100.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pinch-point contact diameter
  min: 1
  max: 4
  unit: mm
  note: apex face of a point (P) grasp, small enough that the cloth folds around it
- name: opposing line length
  min: 10
  max: 60
  unit: mm
  note: longer lines transmit more torque; the review's shoulder-rotation gripper
    was widened for exactly this
- name: line-ridge contact width
  min: 1
  max: 5
  unit: mm
  note: width of the ridge that forms the L entity
- name: support-plane side
  min: 15
  max: 50
  unit: mm
  note: flat pad for plane contacts and for sliding flat on the media
- name: point-grasp pyramid height / pinch-box depth
  min: 0.5
  max: 1.0
  unit: ratio
  note: Nayak et al. set the square-pyramid point volume height h = a/2, half the
    pinch-box side a along the jaw-closing axis
- name: pinch-box depth along jaw-closing axis
  min: 2
  max: 10
  unit: mm
  note: a in Nayak's axis-aligned pinch volume; captured cloth is squeezed toward
    its centre on closure
- name: ridge orientation to jaw axis
  min: 0
  max: 90
  unit: deg
  note: parallel for an edge clamp, near-perpendicular for a fold nip
references:
- doi: null
  arxiv: '1906.08202'
  title: A Grasping-centered Analysis for Cloth Manipulation
  year: 2019
  resolved: true
- doi: null
  arxiv: '2609.29340'
  title: A Simple Gripper Interface for Simulator-Agnostic Cloth Manipulation
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.8
status: verified
restricted: false
notes: 'Review/analysis paper: it prints nothing, so both evidence lists are empty;
  its value is the parameterisation of the contact face (P/L/plane), which the library
  currently holds only as pad_plain (the plane case). Overlaps pad_plain and the tip
  family; it argues for a tip-insert series rather than one shape. bio_scale_mm [10,100]
  is not reported by the source: it is the usual fingertip-pad-to-palm envelope of
  a human hand, and the sources work at gripper scale. print_scale_mm 20-60 mm chosen
  as a tip insert that bolts to the existing pad interface inside the 5-150 mm brick
  band. The Nayak full text arrived with its equations stripped, so only the h = a/2
  relation and the volume shapes are quoted, no mesh or error numbers.'
provenance:
  query: cloth grasping gripper
  seed: s177
  source: arxiv
  worker: s177
  batch: 1
---

# Point-line-plane cloth oppositional grasp

Organism: Homo sapiens (human hand prehension, via Iberall's virtual fingers).

Structure. The hand holds a sheet between opposing virtual fingers: functional contact faces, namely a fingertip pulp point, a line of aligned fingertips or a finger ridge, and a broad palm plane, that press from opposite directions. Borras et al. carry those three contact geometries over to textiles as points (P), lines (L) and planes.

Function. Lets one hand pin a cloth corner, clamp a fold or edge, or press a whole patch, deciding how much area and how much torque it transmits into a shapeless sheet. Line-to-line grasps transmit clearly more torque than pinches.

Mechanism. Cloth conforms to the gripper geometry, so the shape of the contact patch rather than the shape of the object defines the grasp. A point grasp pins a small patch and lets the rest pivot; two opposing lines nip a fold along a length and can drag or twist it; a plane presses a patch against a counter-face and can slide over it. In the review, grippers redesigned from short line contacts to longer ones transmitted torque better and cut learning time.

Scale: organism 10 to 100 mm; proposed brick 20 to 60 mm.

References:
- A Grasping-centered Analysis for Cloth Manipulation (2019), arXiv:1906.08202
- A Simple Gripper Interface for Simulator-Agnostic Cloth Manipulation (2026), arXiv:2609.29340

Notes. Review/analysis paper: it prints nothing, so both evidence lists are empty; its value is the parameterisation of the contact face (P/L/plane), which the library currently holds only as pad_plain (the plane case). Overlaps pad_plain and the tip family; it argues for a tip-insert series rather than one shape. bio_scale_mm [10,100] is not reported by the source: it is the usual fingertip-pad-to-palm envelope of a human hand, and the sources work at gripper scale. print_scale_mm 20-60 mm chosen as a tip insert that bolts to the existing pad interface inside the 5-150 mm brick band. The Nayak full text arrived with its equations stripped, so only the h = a/2 relation and the volume shapes are quoted, no mesh or error numbers.
