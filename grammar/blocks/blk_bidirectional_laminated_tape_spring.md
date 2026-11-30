---
id: blk_bidirectional_laminated_tape_spring
name: Bidirectional laminated tape spring finger
organism: none; deployable tape-spring gripper appendage (GRIP-tape finger), two spring-steel
  tape-measure strips
structure: Two thin curved strips laid side by side with concave faces opposed and
  joined along their edges, so the pair still rolls up but acts as one beam when deployed.
  Two such laminates form a triangular appendage whose inner faces are the gripping
  surface and whose short end buckles into a rolling hinge.
function: 'Serves as arm and jaw at once: it unspools from a compact coil, carries
  transverse and compressive load along its whole length, and grips anywhere between
  the inner faces, so no tip motor or cabling is needed. Equal unspool on one side
  and retraction on the other conveys the object.'
mechanism: A straight tape spring resists load through the shell-like curvature of
  its cross-section, then fails by nucleating a transverse fold that rolls along the
  strip at near-constant moment, so buckling force fits an inverse law in length with
  an offset. Opposing two curvatures removes the weak convex-loading and torsional
  directions, beating both same-direction double-stack orientations while staying
  spoolable. Because the fold is a smooth rolling hinge the arm is stiff in line yet
  locally compliant, giving collision-safe soft contact and a reconfigurable bend
  at any point.
bio_scale_mm:
- 200.0
- 200.0
print_scale_mm:
- 80.0
- 150.0
fdm_evidence: []
other_print_evidence:
- Tape-extruder roller housings, described only as 3D-printed cases with material
  and process unstated, He 2024
actuation:
- servo
- passive
parameters:
- name: layer_count
  min: 1
  max: 2
  unit: strips
  note: single, same-direction stack, or opposed bidirectional pair; bidirectional
    strongest
- name: strip_thickness_mm
  min: 0.4
  max: 2.0
  unit: mm
  note: proposed for a printed PETG/PLA ribbon; steel tape thickness not stated
- name: strip_width_mm
  min: 6
  max: 25
  unit: mm
  note: proposed; fold line spans the width so width sets snap moment
- name: bond_web_width_mm
  min: 2
  max: 12
  unit: mm
  note: adhesive applied along the sides of the two tapes; width not reported
- name: extended_length_mm
  min: 100
  max: 300
  unit: mm
  note: force falls as 1/length at near-constant moment
- name: load_arm_mm
  min: 100
  max: 250
  unit: mm
  note: load cell sat 200 mm from the tape start
references:
- doi: 10.1126/sciadv.adt5905
  arxiv: null
  title: Grasping and rolling in-plane manipulation using deployable tape spring appendages
  year: 2024
  resolved: true
tags:
- grasp
- reach
- stiffen
- conform
- lock
confidence: 0.6
status: verified
restricted: false
notes: 'Measured: peak buckling force 4.97 N falling to 4.915 N after 4000 cycles
  (-1.8%); buckling angle 1.28 deg to 1.16 deg; load arm 200 mm; rotation reversed
  at 16.5 deg; 7 motors total. No snap time and no filament reported. Same-direction
  double stack gave almost double a single tape, but the bidirectional pair beat the
  average of the two stacked orientations. NO FDM EVIDENCE in the seed: appendages
  are spring steel, only extruder cases are printed, so fdm_evidence is empty. bio_scale_mm
  [200,200] is the only reported device length (organism none); print_scale_mm [80,150]
  is my choice - a finger-length snap ribbon under the 200 mm test arm and inside
  the 5-150 mm brick limit. Print risk: run the fold across the ribbon width so peak
  strain is in-plane, not on a layer boundary. Overlap: adds a measured 4.97 N snap
  force plus fatigue data to tip_bistable (flytrap snap), whose snap_n 1-10 N range
  has no such data; also a snapping antagonist candidate for return_strip, a strip
  analogue of wrist_waterbomb''s constant-force panel, and a feed partner for spool.'
provenance:
  query: tape spring bistable gripper
  seed: s008
  source: s2
  worker: s008
  batch: 4
---

# Bidirectional laminated tape spring finger

Organism: none; deployable tape-spring gripper appendage (GRIP-tape finger), two spring-steel tape-measure strips.

Structure. Two thin curved strips laid side by side with concave faces opposed and joined along their edges, so the pair still rolls up but acts as one beam when deployed. Two such laminates form a triangular appendage whose inner faces are the gripping surface and whose short end buckles into a rolling hinge.

Function. Serves as arm and jaw at once: it unspools from a compact coil, carries transverse and compressive load along its whole length, and grips anywhere between the inner faces, so no tip motor or cabling is needed. Equal unspool on one side and retraction on the other conveys the object.

Mechanism. A straight tape spring resists load through the shell-like curvature of its cross-section, then fails by nucleating a transverse fold that rolls along the strip at near-constant moment, so buckling force fits an inverse law in length with an offset. Opposing two curvatures removes the weak convex-loading and torsional directions, beating both same-direction double-stack orientations while staying spoolable. Because the fold is a smooth rolling hinge the arm is stiff in line yet locally compliant, giving collision-safe soft contact and a reconfigurable bend at any point.

Scale: organism 200 to 200 mm; proposed brick 80 to 150 mm.

Other print evidence (not FDM):
- Tape-extruder roller housings, described only as 3D-printed cases with material and process unstated, He 2024

References:
- Grasping and rolling in-plane manipulation using deployable tape spring appendages (2024), doi:10.1126/sciadv.adt5905

Notes. Measured: peak buckling force 4.97 N falling to 4.915 N after 4000 cycles (-1.8%); buckling angle 1.28 deg to 1.16 deg; load arm 200 mm; rotation reversed at 16.5 deg; 7 motors total. No snap time and no filament reported. Same-direction double stack gave almost double a single tape, but the bidirectional pair beat the average of the two stacked orientations. NO FDM EVIDENCE in the seed: appendages are spring steel, only extruder cases are printed, so fdm_evidence is empty. bio_scale_mm [200,200] is the only reported device length (organism none); print_scale_mm [80,150] is my choice - a finger-length snap ribbon under the 200 mm test arm and inside the 5-150 mm brick limit. Print risk: run the fold across the ribbon width so peak strain is in-plane, not on a layer boundary. Overlap: adds a measured 4.97 N snap force plus fatigue data to tip_bistable (flytrap snap), whose snap_n 1-10 N range has no such data; also a snapping antagonist candidate for return_strip, a strip analogue of wrist_waterbomb's constant-force panel, and a feed partner for spool.
