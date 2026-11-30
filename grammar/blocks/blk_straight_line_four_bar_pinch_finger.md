---
id: blk_straight_line_four_bar_pinch_finger
name: Straight-line four-bar pinch finger
organism: none (engineered composed-linkage finger; the paper names no organism, though
  it labels the joint with human finger anatomy)
structure: A finger built from several linkage loops, one of which is proportioned
  as a straight-line generator so that one fingertip tracks a vertical line as the
  fingers close.
function: Pinches small and thin objects (the paper tests small and thin items) by
  approaching them square-on with no sideways drift, while the same finger still delivers
  a powerful enveloping grasp.
mechanism: The loop geometry was optimized with a genetic algorithm against fingertip
  trajectory error, giving a vertical displacement error below 0.3 mm and a linear
  deviation below 1 percent, so the approach path stays straight at the small gaps
  where a rotary fingertip would sweep sideways and push a thin object away. Power
  comes from a separate envelope loop sized for uniformity of force distribution across
  the contact, so the wrap mode loads the object evenly instead of pinching it at
  one point.
bio_scale_mm:
- 60.0
- 90.0
print_scale_mm:
- 60.0
- 95.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: fingertip vertical displacement error
  min: 0
  max: 0.3
  unit: mm
  note: 'stated: optimized configuration gives vertical displacement error less than
    0.3 mm'
- name: fingertip path linear deviation
  min: 0
  max: 1
  unit: '%'
  note: 'stated: linear deviation less than 1%'
- name: optimized link lengths of the straight-line loop
  min: null
  max: null
  unit: mm
  note: not reported in the abstract; the GA result is in the paper
- name: loops in the composed finger
  min: 2
  max: 3
  unit: count
  note: abstract says 'composed multiple-linkage mechanism' without a count; 2 = pinch
    loop plus envelope loop, proposed
- name: finger length
  min: 60
  max: 95
  unit: mm
  note: not reported; proposed for a cobot pinch finger
references:
- doi: 10.1109/lra.2024.3369941
  arxiv: null
  title: Optimal Design of Linkage-Driven Underactuated Hand for Precise Pinching
    and Powerful Grasping
  year: 2024
  resolved: true
tags:
- grasp
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: same behaviour family as blk_peaucellier_straight_line_pinch_joint
  (bricks.json:3111); this reference adds a quantified error budget (sub-0.3 mm vertical
  error, under 1% path deviation) that a printed template can be tested against, which
  the existing straight-line card does not give. Also a second printed build case
  for blk_single_dof_four_bar_finger_linkage (bricks.json:3741). The load-bearing
  doubt for us: 0.3 mm is the same order as FDM layer height, in-plane tolerance and
  printed pin-joint play, so a printed version must hold clearance well under that
  or the mechanism''s advantage is lost - the number is a fabrication spec, not just
  a performance claim, and it is the reason confidence is not higher. No fabrication,
  material, servo model or link lengths in the abstract; experiments are reported
  so a prototype exists, but the process is unstated, hence both evidence lists are
  empty. Split with the sibling card below because the same paper contributes two
  distinct mechanisms. bio_scale_mm [60,90] mm is the human finger the pinch geometry
  imitates (general anatomy, not source-reported).'
provenance:
  query: linkage-driven underactuated finger printed servo
  seed: k007
  source: s2
  worker: k007
  batch: 2
---

# Straight-line four-bar pinch finger

Organism: none (engineered composed-linkage finger; the paper names no organism, though it labels the joint with human finger anatomy).

Structure. A finger built from several linkage loops, one of which is proportioned as a straight-line generator so that one fingertip tracks a vertical line as the fingers close.

Function. Pinches small and thin objects (the paper tests small and thin items) by approaching them square-on with no sideways drift, while the same finger still delivers a powerful enveloping grasp.

Mechanism. The loop geometry was optimized with a genetic algorithm against fingertip trajectory error, giving a vertical displacement error below 0.3 mm and a linear deviation below 1 percent, so the approach path stays straight at the small gaps where a rotary fingertip would sweep sideways and push a thin object away. Power comes from a separate envelope loop sized for uniformity of force distribution across the contact, so the wrap mode loads the object evenly instead of pinching it at one point.

Scale: organism 60 to 90 mm; proposed brick 60 to 95 mm.

References:
- Optimal Design of Linkage-Driven Underactuated Hand for Precise Pinching and Powerful Grasping (2024), doi:10.1109/lra.2024.3369941

Notes. Overlap: same behaviour family as blk_peaucellier_straight_line_pinch_joint (bricks.json:3111); this reference adds a quantified error budget (sub-0.3 mm vertical error, under 1% path deviation) that a printed template can be tested against, which the existing straight-line card does not give. Also a second printed build case for blk_single_dof_four_bar_finger_linkage (bricks.json:3741). The load-bearing doubt for us: 0.3 mm is the same order as FDM layer height, in-plane tolerance and printed pin-joint play, so a printed version must hold clearance well under that or the mechanism's advantage is lost - the number is a fabrication spec, not just a performance claim, and it is the reason confidence is not higher. No fabrication, material, servo model or link lengths in the abstract; experiments are reported so a prototype exists, but the process is unstated, hence both evidence lists are empty. Split with the sibling card below because the same paper contributes two distinct mechanisms. bio_scale_mm [60,90] mm is the human finger the pinch geometry imitates (general anatomy, not source-reported).
