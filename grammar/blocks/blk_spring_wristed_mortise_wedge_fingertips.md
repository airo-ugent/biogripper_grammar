---
id: blk_spring_wristed_mortise_wedge_fingertips
name: Spring-wristed mortise wedge fingertips
organism: None claimed by source (mortise-and-tenon tip geometry; the pinch-to-envelop
  sequence imitates human hand grasp categories, stated as movements, not anatomy
  - my analogy)
structure: A two-finger gripper in which a motor, trapezoidal leadscrew and nut drive
  a four-bar linkage; each finger embeds a steel compression spring, each fingertip
  is a sharp wedge carried on a torsional spring hinge and faced with a cast silicone
  pad, and the two flat tips overlap mortise-and-tenon style to zero gap. The 298.73
  g prototype mounted on a UR5 opens and closes through 124.4 deg and 90 deg.
function: 'It picks thin and flat surgical instruments of random shape from flat or
  uneven surfaces, holding up to 606.73 g, through a four-step sequence: touch down,
  flatten parallel to the table, stand the fingers perpendicular to pinch, then close
  past the centreline so the wedge tips overlap and the pads envelop the tool.'
mechanism: The leadscrew turns motor rotation into linear travel that scissors the
  four-bar workspace open and closed, and its helix angle makes the drive precise
  and effectively self-holding. The linear spring lets a finger shorten against table
  shock and collisions, while the torsional-spring wrists let each wedge lie flat
  on the surface during approach and then hinge up for the pinch, so the tip geometry,
  not the arm trajectory, makes the surface-adjacent grasp work. In the envelop stage
  the fingertips cross the central axis until the mortise and tenon meet, and the
  soft pad conforms over a large contact area for a stable hold.
bio_scale_mm:
- 19.0
- 95.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence:
- SurgGrip chassis, base linkages, fingers, fingertips and connectors printed in acrylic
  resin (3D Systems VisiJet M3 Crystal) on a ProJet HD 3000 material-jetting printer,
  Kim et al. 2022
- Fingertip pads cast in Dragon Skin 20 silicone elastomer on a 3D-printed mould,
  Kim et al. 2022
actuation:
- servo
- passive
parameters:
- name: leadscrew diameter
  min: 10
  max: 10
  unit: mm
  note: rolled steel C45, trapezoidal
- name: leadscrew pitch
  min: 2
  max: 2
  unit: mm
  note: stated; sets finger travel per motor turn
- name: finger linear spring rate
  min: 1.5
  max: 1.5
  unit: N/mm
  note: compression spring stiffness that absorbs table shock
- name: linear spring free length
  min: 19
  max: 19
  unit: mm
  note: stated; the compliance sits inside the finger outline
- name: fingertip torsion spring torque
  min: 35
  max: 35
  unit: N.mm
  note: maximum torque of the wedge-tip hinge spring
- name: workspace open angle
  min: 124.4
  max: 124.4
  unit: deg
  note: stated for the assembled prototype
- name: workspace closed angle
  min: 90
  max: 90
  unit: deg
  note: stated; fingers perpendicular to the table at pinch
- name: maximum grasped load
  min: 606.73
  max: 606.73
  unit: g
  note: best demonstrated grasp mass of the resin build
references:
- doi: 10.1007/s11012-022-01594-6
  arxiv: null
  title: 'SurgGrip: a compliant 3D printed gripper for vision-based grasping of surgical
    thin instruments'
  year: 2022
  resolved: true
tags:
- grasp
- wrap
- conform
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: shares the zero-gap overlapping wedge tips with blk_zero_gap_overlapping_mortise_fingertips
  (that brick lists no printed evidence; this card supplies the full hybrid-build
  evidence, the spring-wristed fingertip hinge and the size/load values) and the non-backdrivable
  drive with blk_self_locking_leadscrew_finger_joint. The new element is the torsional-spring
  wrist that lets a linkage finger lie flat, pinch, then envelop in one stroke, which
  suits scraping and wiping right off a curved surface. No FDM evidence: the source
  prints on a resin material-jetting machine and casts the pads, so fdm_evidence is
  empty by the no-inference rule. bio_scale_mm is the robot''s own scale, not an organism''s:
  19 mm is the spring free length, 95 mm my estimate of a finger link on a 300 g two-finger
  gripper (no explicit finger length in the text). print_scale_mm 60-120 mm is one
  finger-plus-tip brick. An FDM reprint would replace the steel springs with printed
  TPU flexures and the cast pad with an FDM TPU insert.'
provenance:
  query: single servo linkage finger 3D printed gripper
  seed: k006
  source: s2
  worker: k006
  batch: 2
---

# Spring-wristed mortise wedge fingertips

Organism: None claimed by source (mortise-and-tenon tip geometry; the pinch-to-envelop sequence imitates human hand grasp categories, stated as movements, not anatomy - my analogy).

Structure. A two-finger gripper in which a motor, trapezoidal leadscrew and nut drive a four-bar linkage; each finger embeds a steel compression spring, each fingertip is a sharp wedge carried on a torsional spring hinge and faced with a cast silicone pad, and the two flat tips overlap mortise-and-tenon style to zero gap. The 298.73 g prototype mounted on a UR5 opens and closes through 124.4 deg and 90 deg.

Function. It picks thin and flat surgical instruments of random shape from flat or uneven surfaces, holding up to 606.73 g, through a four-step sequence: touch down, flatten parallel to the table, stand the fingers perpendicular to pinch, then close past the centreline so the wedge tips overlap and the pads envelop the tool.

Mechanism. The leadscrew turns motor rotation into linear travel that scissors the four-bar workspace open and closed, and its helix angle makes the drive precise and effectively self-holding. The linear spring lets a finger shorten against table shock and collisions, while the torsional-spring wrists let each wedge lie flat on the surface during approach and then hinge up for the pinch, so the tip geometry, not the arm trajectory, makes the surface-adjacent grasp work. In the envelop stage the fingertips cross the central axis until the mortise and tenon meet, and the soft pad conforms over a large contact area for a stable hold.

Scale: organism 19 to 95 mm; proposed brick 60 to 120 mm.

Other print evidence (not FDM):
- SurgGrip chassis, base linkages, fingers, fingertips and connectors printed in acrylic resin (3D Systems VisiJet M3 Crystal) on a ProJet HD 3000 material-jetting printer, Kim et al. 2022
- Fingertip pads cast in Dragon Skin 20 silicone elastomer on a 3D-printed mould, Kim et al. 2022

References:
- SurgGrip: a compliant 3D printed gripper for vision-based grasping of surgical thin instruments (2022), doi:10.1007/s11012-022-01594-6

Notes. OVERLAP: shares the zero-gap overlapping wedge tips with blk_zero_gap_overlapping_mortise_fingertips (that brick lists no printed evidence; this card supplies the full hybrid-build evidence, the spring-wristed fingertip hinge and the size/load values) and the non-backdrivable drive with blk_self_locking_leadscrew_finger_joint. The new element is the torsional-spring wrist that lets a linkage finger lie flat, pinch, then envelop in one stroke, which suits scraping and wiping right off a curved surface. No FDM evidence: the source prints on a resin material-jetting machine and casts the pads, so fdm_evidence is empty by the no-inference rule. bio_scale_mm is the robot's own scale, not an organism's: 19 mm is the spring free length, 95 mm my estimate of a finger link on a 300 g two-finger gripper (no explicit finger length in the text). print_scale_mm 60-120 mm is one finger-plus-tip brick. An FDM reprint would replace the steel springs with printed TPU flexures and the cast pad with an FDM TPU insert.
