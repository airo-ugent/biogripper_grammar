---
id: blk_inner_wall_wiper_on_flexible_arm
name: Inner-wall wiper on flexible arm
organism: none (flexible cleaning arm of a heat-exchanger tube cleaning robot)
structure: A dual-wheel cross-drive body that travels inside a tube plus a slender
  flexible arm carried out to the tube mouth, with a gear-rack stage that aligns the
  arm and a cam that propels and loads it radially. Body and cleaning arm are separate
  modules joined by bolted connections.
function: It cleans the inside of narrow tubes that a rigid tool cannot enter or steer,
  and switches between adjacent tubes fast enough to be practical on a tube bundle.
  The modular split means a worn wiper is replaced as an assembly rather than rebuilt.
mechanism: Springing a compliant element outward against a concave wall gives an extended
  contact band that follows the bore curvature, which is the loading an inside corner
  or a grout line needs, and the cam sets how far the element is deflected and therefore
  the contact load. A printed version is a TPU blade or bristle finger held outward
  by the jaw, with load set by deflection and stiffness graded by infill. No wiper
  geometry, contact force or cleaning fraction is reported, so the deflection-load
  relation is the thing to measure.
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
- other
parameters:
- name: tube_bore_mm
  min: 10
  max: 60
  unit: mm
  note: proposed; the source says narrow pipelines and heat-exchange tubes but gives
    no bore
- name: arm_deflection_mm
  min: 2
  max: 15
  unit: mm
  note: proposed radial deflection that sets contact load
- name: contact_band_mm
  min: 5
  max: 20
  unit: mm
  note: proposed width of the wiper face that bears on the wall
- name: arm_length_mm
  min: 30
  max: 90
  unit: mm
  note: proposed print scale for a fingertip cantilever
- name: wall_thickness_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed TPU cantilever wall
- name: tube_switch_time_s
  min: 0
  max: 30
  unit: s
  note: source reports pipe-switching times under 30 s; a benchmark for a swap-in
    brick
- name: joint_type
  min: null
  max: null
  unit: null
  note: bolted modular body and cleaning arm in the source; printed analogue is snap
    or TPU pin
references:
- doi: 10.3390/electronics14122321
  arxiv: null
  title: Development of a Pipeline-Cleaning Robot for Heat-Exchanger Tubes
  year: 2025
  resolved: true
tags:
- conform
- wipe
- scrape
- reach
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Abstract only; this hit shipped no text_file, so nothing beyond the abstract
  was read. What the abstract reports: dual-wheel cross-drive for motion stability,
  a gear-rack alignment mechanism plus a cam-based propulsion system for autonomous
  deployment and cleaning through a flexible arm, a modular body and cleaning-arm
  split joined by bolted connections, vision-guided control for positioning and task
  scheduling inside the primary pipeline, and pipe-switching times under 30 s, with
  no numeric cleaning-performance value at all. No FDM or any printing evidence anywhere
  in this seed, so confidence reflects only whether the geometry prints, not whether
  anyone printed it. bio_scale_mm 10-40 is my estimate of a heat-exchanger tube bore
  and is NOT a source number; print_scale_mm chosen so the wiper cantilever reads
  as a fingertip brick. Overlap: the wiper element overlaps pad_bristle (bristle array
  on the arm) and pad_core (conforming contact liner); the opposed-load bracing idea
  is carried by the separate pressing-brace card from the sewer paper, and the two
  are complementary, this one supplying conformal contact on a concave face and that
  one supplying the reaction force. The brick''s real contribution is the inside-of-a-curve
  loading problem, which is the gripper''s hardest case when wiping concave surfaces.'
provenance:
  query: grout cleaning robot
  seed: k007
  source: s2
  worker: k007
  batch: 4
---

# Inner-wall wiper on flexible arm

Organism: none (flexible cleaning arm of a heat-exchanger tube cleaning robot).

Structure. A dual-wheel cross-drive body that travels inside a tube plus a slender flexible arm carried out to the tube mouth, with a gear-rack stage that aligns the arm and a cam that propels and loads it radially. Body and cleaning arm are separate modules joined by bolted connections.

Function. It cleans the inside of narrow tubes that a rigid tool cannot enter or steer, and switches between adjacent tubes fast enough to be practical on a tube bundle. The modular split means a worn wiper is replaced as an assembly rather than rebuilt.

Mechanism. Springing a compliant element outward against a concave wall gives an extended contact band that follows the bore curvature, which is the loading an inside corner or a grout line needs, and the cam sets how far the element is deflected and therefore the contact load. A printed version is a TPU blade or bristle finger held outward by the jaw, with load set by deflection and stiffness graded by infill. No wiper geometry, contact force or cleaning fraction is reported, so the deflection-load relation is the thing to measure.

Scale: organism 10 to 40 mm; proposed brick 30 to 90 mm.

References:
- Development of a Pipeline-Cleaning Robot for Heat-Exchanger Tubes (2025), doi:10.3390/electronics14122321

Notes. Abstract only; this hit shipped no text_file, so nothing beyond the abstract was read. What the abstract reports: dual-wheel cross-drive for motion stability, a gear-rack alignment mechanism plus a cam-based propulsion system for autonomous deployment and cleaning through a flexible arm, a modular body and cleaning-arm split joined by bolted connections, vision-guided control for positioning and task scheduling inside the primary pipeline, and pipe-switching times under 30 s, with no numeric cleaning-performance value at all. No FDM or any printing evidence anywhere in this seed, so confidence reflects only whether the geometry prints, not whether anyone printed it. bio_scale_mm 10-40 is my estimate of a heat-exchanger tube bore and is NOT a source number; print_scale_mm chosen so the wiper cantilever reads as a fingertip brick. Overlap: the wiper element overlaps pad_bristle (bristle array on the arm) and pad_core (conforming contact liner); the opposed-load bracing idea is carried by the separate pressing-brace card from the sewer paper, and the two are complementary, this one supplying conformal contact on a concave face and that one supplying the reaction force. The brick's real contribution is the inside-of-a-curve loading problem, which is the gripper's hardest case when wiping concave surfaces.
