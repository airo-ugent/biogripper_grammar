---
id: blk_lamellar_toe_roll_in_angle_control
name: Lamellar toe roll-in angle control
organism: Gekkonidae (geckos); hierarchical reversible adhesive bio-toe (Wang, Wang
  and Dai)
structure: 'Lower layer: tabular lamellae carrying the dry-adhesive face. Upper layer:
  a soft bidirectionally bending actuator built from four internally connected square
  cavities under an inextensible belly, so it curls down on positive pressure and
  curls up on negative pressure.'
function: An adhesive toe that changes its own curvature to suit a wide range of object
  sizes, sticks after a very light squeeze even when it arrives tilted, and lets go
  reliably without a separate peel tool - used by the authors as the basic unit of
  both a gripper and a wall-climbing robot foot.
mechanism: 'Adhesion is switched by contact angle: setae standing about 30 deg off
  the surface barely stick, and rolling the toe in flattens them while shear builds
  adhesion, so the same surface gives grip and release purely by posture. The compliant
  lamellae behave as soft springs that take up the normal flattening during preload,
  which is why intimate contact is reached below 0.5 N and survives a plus or minus
  10 deg tilt in approach. Rolling the toe up with negative pressure supplies enough
  rebound to cross the critical detachment angle, reported as a 100% release success.'
bio_scale_mm:
- 8.0
- 30.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence:
- elastic actuator and bio-lamellae characterised with a Mooney-Rivlin finite-element
  model and silicone-class soft parts; fabrication route not stated as printing, Wang
  2023
actuation:
- pneumatic
- tendon
- servo
parameters:
- name: actuator radius of curvature
  min: 65
  max: 65
  unit: mm
  note: source Table 1 (R); wider, higher cavities and thinner walls bend better
- name: cavity wall thickness
  min: 1.5
  max: 1.5
  unit: mm
  note: source Table 1 (d2)
- name: cavity centre angle
  min: 10
  max: 10
  unit: deg
  note: source Table 1 (theta1)
- name: inter-cavity rib radius
  min: 6
  max: 6
  unit: mm
  note: source Table 1 (r)
- name: approach tilt tolerated
  min: -10
  max: 10
  unit: deg
  note: 'source: 60% contact rate maintained within this tilt'
- name: squeeze preload
  min: 0
  max: 0.5
  unit: N
  note: 'source: adhesion contact needs far less squeeze than friction'
- name: shear adhesion to preload ratio
  min: 12
  max: 12
  unit: '-'
  note: 'source: tabular bio-lamellae; stated as better than most adhesion and friction
    gripping units'
- name: cavities per toe
  min: 4
  max: 4
  unit: count
  note: 'source: four internally connected square cavities plus abdomen'
references:
- doi: 10.3390/biomimetics8010040
  arxiv: null
  title: Reversible Adhesive Bio-Toe with Hierarchical Structure Inspired by Gecko
  year: 2023
  resolved: true
tags:
- adhere
- conform
- grasp
- reach
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: blk_gecko_setal_fibrillar_array, blk_gecko_setal_dry_adhesion_cast_skin
  and blk_gecko_toe_pad_self_peeling_release already own the setal face and the peel
  idea; this card contributes lamella-level geometry (R, cavity wall and angle, rib
  radius) plus the measured shear:preload of about 12 and the 60% contact rate at
  0.5 N and plus or minus 10 deg tilt, which is exactly the tilt tolerance a wiping
  fingertip needs. Also relates to blk_two_scale_hardness_graded_gecko_adhesion_pad
  and blk_gecko_skin_friction_lining_for_enveloping_grasp. Confidence held at 0.5:
  a TPU/PETG print can reproduce the cavity stack and the tabular lamellae as macro-slats,
  but nothing here shows a filament print of the adhesive face, so the fibrillar layer
  would be a bonded laminate; the source does not state any print process, hence empty
  fdm_evidence. bio_scale_mm is the toe level implied by the hierarchy (spatula-seta-lamella-toe),
  not a reported measurement; print_scale_mm proposed for one printed toe unit on
  a cobot finger. The open text I could read stops before the methods, so material
  grades are unconfirmed.'
provenance:
  query: gecko adhesive tendon-driven gripper load sharing
  seed: g032
  source: s2
  worker: g032
  batch: 3
---

# Lamellar toe roll-in angle control

Organism: Gekkonidae (geckos); hierarchical reversible adhesive bio-toe (Wang, Wang and Dai).

Structure. Lower layer: tabular lamellae carrying the dry-adhesive face. Upper layer: a soft bidirectionally bending actuator built from four internally connected square cavities under an inextensible belly, so it curls down on positive pressure and curls up on negative pressure.

Function. An adhesive toe that changes its own curvature to suit a wide range of object sizes, sticks after a very light squeeze even when it arrives tilted, and lets go reliably without a separate peel tool - used by the authors as the basic unit of both a gripper and a wall-climbing robot foot.

Mechanism. Adhesion is switched by contact angle: setae standing about 30 deg off the surface barely stick, and rolling the toe in flattens them while shear builds adhesion, so the same surface gives grip and release purely by posture. The compliant lamellae behave as soft springs that take up the normal flattening during preload, which is why intimate contact is reached below 0.5 N and survives a plus or minus 10 deg tilt in approach. Rolling the toe up with negative pressure supplies enough rebound to cross the critical detachment angle, reported as a 100% release success.

Scale: organism 8 to 30 mm; proposed brick 30 to 80 mm.

Other print evidence (not FDM):
- elastic actuator and bio-lamellae characterised with a Mooney-Rivlin finite-element model and silicone-class soft parts; fabrication route not stated as printing, Wang 2023

References:
- Reversible Adhesive Bio-Toe with Hierarchical Structure Inspired by Gecko (2023), doi:10.3390/biomimetics8010040

Notes. Overlap: blk_gecko_setal_fibrillar_array, blk_gecko_setal_dry_adhesion_cast_skin and blk_gecko_toe_pad_self_peeling_release already own the setal face and the peel idea; this card contributes lamella-level geometry (R, cavity wall and angle, rib radius) plus the measured shear:preload of about 12 and the 60% contact rate at 0.5 N and plus or minus 10 deg tilt, which is exactly the tilt tolerance a wiping fingertip needs. Also relates to blk_two_scale_hardness_graded_gecko_adhesion_pad and blk_gecko_skin_friction_lining_for_enveloping_grasp. Confidence held at 0.5: a TPU/PETG print can reproduce the cavity stack and the tabular lamellae as macro-slats, but nothing here shows a filament print of the adhesive face, so the fibrillar layer would be a bonded laminate; the source does not state any print process, hence empty fdm_evidence. bio_scale_mm is the toe level implied by the hierarchy (spatula-seta-lamella-toe), not a reported measurement; print_scale_mm proposed for one printed toe unit on a cobot finger. The open text I could read stops before the methods, so material grades are unconfirmed.
