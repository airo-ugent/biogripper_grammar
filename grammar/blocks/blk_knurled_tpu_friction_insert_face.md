---
id: blk_knurled_tpu_friction_insert_face
name: Knurled TPU friction insert face
organism: None reported (FFF knurled inserts in a PLA jaw; the biological analogue
  is primate friction-ridge fingertip skin)
structure: Three loose soft inserts seated in slots in a rigid printed jaw, their
  contact faces either smooth or cut with a crossed diamond knurl of raised ridges.
  The inserts press-fit and are swapped out when worn without reprinting the jaw.
function: Raises the tangential force needed to pull a steel part out of the jaw with
  no vacuum, glue or moulded rubber, and stops the payload slipping under the robot's
  own accelerations. The biological counterpart is friction-ridge skin, which grips
  by ridge contact rather than suction.
mechanism: Raised ridges concentrate the load into asperity contacts that penetrate
  the counterface, so sliding must plough through soft elastomer as well as shear
  adhesive junctions, adding a deformation term to the friction force. The stiffer
  TPU 30D loads those asperities harder and out-gripped the softer TPE 88 in every
  pairing, while the compliant insert also spreads real contact area over the curved
  casing. Measured on a rigid jaw at 15, 35 and 50 N per jaw pulling at 10 mm/s, the
  knurl raised µ from 0.15-0.21 for plain PLA to 0.69-0.79, an increase of up to 411
  percent, with no slip in 500 cobot cycles.
bio_scale_mm:
- 8.0
- 15.0
print_scale_mm:
- 10.0
- 45.0
fdm_evidence:
- smooth and knurled jaw inserts, TPU 30D (Fiberlogy Fiberflex) and TPE 88 (RubberJet),
  Original Prusa i3 MK3S with a Flexion extruder, Suder et al. 2021
- the rigid PLA jaw carriers holding those inserts, Prusament PLA on the same printer,
  Suder et al. 2021
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: insert face pattern
  min: null
  max: null
  unit: null
  note: binary smooth vs crossed knurl; knurl won against both elastomers at all three
    grip forces
- name: layer height
  min: 0.2
  max: 0.2
  unit: mm
  note: PrusaSlicer 2.3.0; the ridge crest geometry is set by this and the next two
- name: nozzle diameter
  min: 0.4
  max: 0.4
  unit: mm
  note: 1.75 mm filament
- name: perimeter shells
  min: 2
  max: 2
  unit: count
  note: 100% infill, 210 C nozzle for flexible, 60 C bed, 45 mm/s perimeter, 80 mm/s
    infill
- name: inserts per jaw
  min: 3
  max: 3
  unit: count
  note: discrete pads rather than one continuous face, so a worn patch is replaced
    alone
- name: insert mass budget
  min: 0.35
  max: 0.35
  unit: g
  note: jaw went 10.15 g to 10.5 g with three inserts; the 500 g YuMi payload left
    only 12 g per jaw
- name: shear friction coefficient, knurled TPU 30D
  min: 0.69
  max: 0.79
  unit: '-'
  note: against a steel motor casing, 15 to 50 N per jaw, mu = Ff / (2 FGR)
- name: shear friction coefficient, plain PLA jaw
  min: 0.15
  max: 0.21
  unit: '-'
  note: the baseline to beat; smooth TPU 30D gave 0.46-0.61 and TPE 88 0.25-0.51
references:
- doi: 10.17973/mmsj.2021_12_2021127
  arxiv: null
  title: ANALYSIS OF INCREASING THE FRICTION FORCE OF THE ROBOT JAWS BY ADDING 3D
    PRINTED FLEXIBLE INSERTS
  year: 2021
  resolved: true
- doi: 10.1115/1.4067066
  arxiv: null
  title: Modeling Elastic Cable-Surface Friction for Soft Robots
  year: 2024
  resolved: true
tags:
- grasp
- adhere
- conform
- wipe
confidence: 0.9
status: promoted
restricted: false
notes: 'Overlap: biological ridge-friction bricks already exist (blk_fingertip_friction_ridge_grip_skin,
  blk_primate_friction_ridge_moisture_pad, blk_ateline_tail_tip_dermatoglyphic_friction,
  blk_bear_paw_pad_friction_papillae) and so does blk_infill_graded_tpu_friction_face,
  but no knurl or raised-cross-hatch insert brick is in the library; this card''s
  value is the printed µ table and the replaceable-insert format. Matte and Kwok is
  cited only as the second source here that quantifies friction against FDM-printed
  PLA and TPU surfaces (their model needs as few as nine data points and cuts soft-gripper
  tip prediction error from 16.1 to 2.8 percent); it is a cable-on-surface friction
  study, not a gripper pad. bio_scale_mm is NOT from any source: no organism is measured
  in these papers, so 8-15 mm is my stand-in for a primate finger-pulp contact patch
  and needs verification before promotion. print_scale_mm is also proposed, because
  Suder gives no insert dimensions: three inserts on a jaw that itself weighs 10.5
  g for a 16 mm-stroke pneumatic gripper implies roughly a 10-45 mm pad segment. Two
  doubts worth carrying: the softer elastomer (TPE 88) gripped LESS than the harder
  TPU 30D against steel, so softness is not a monotone proxy for friction and the
  seed''s ''TPU 85A'' assumption needs testing per substrate; and mu for the PLA baseline
  fell as grip rose (0.21 to 0.15), so a single mu cannot be quoted for a template.'
provenance:
  query: soft TPU 85A printed gripper pad friction
  seed: g016
  source: s2
  worker: g016
  batch: 3
---

# Knurled TPU friction insert face

Organism: None reported (FFF knurled inserts in a PLA jaw; the biological analogue is primate friction-ridge fingertip skin).

Structure. Three loose soft inserts seated in slots in a rigid printed jaw, their contact faces either smooth or cut with a crossed diamond knurl of raised ridges. The inserts press-fit and are swapped out when worn without reprinting the jaw.

Function. Raises the tangential force needed to pull a steel part out of the jaw with no vacuum, glue or moulded rubber, and stops the payload slipping under the robot's own accelerations. The biological counterpart is friction-ridge skin, which grips by ridge contact rather than suction.

Mechanism. Raised ridges concentrate the load into asperity contacts that penetrate the counterface, so sliding must plough through soft elastomer as well as shear adhesive junctions, adding a deformation term to the friction force. The stiffer TPU 30D loads those asperities harder and out-gripped the softer TPE 88 in every pairing, while the compliant insert also spreads real contact area over the curved casing. Measured on a rigid jaw at 15, 35 and 50 N per jaw pulling at 10 mm/s, the knurl raised µ from 0.15-0.21 for plain PLA to 0.69-0.79, an increase of up to 411 percent, with no slip in 500 cobot cycles.

Scale: organism 8 to 15 mm; proposed brick 10 to 45 mm.

FDM evidence:
- smooth and knurled jaw inserts, TPU 30D (Fiberlogy Fiberflex) and TPE 88 (RubberJet), Original Prusa i3 MK3S with a Flexion extruder, Suder et al. 2021
- the rigid PLA jaw carriers holding those inserts, Prusament PLA on the same printer, Suder et al. 2021

References:
- ANALYSIS OF INCREASING THE FRICTION FORCE OF THE ROBOT JAWS BY ADDING 3D PRINTED FLEXIBLE INSERTS (2021), doi:10.17973/mmsj.2021_12_2021127
- Modeling Elastic Cable-Surface Friction for Soft Robots (2024), doi:10.1115/1.4067066

Notes. Overlap: biological ridge-friction bricks already exist (blk_fingertip_friction_ridge_grip_skin, blk_primate_friction_ridge_moisture_pad, blk_ateline_tail_tip_dermatoglyphic_friction, blk_bear_paw_pad_friction_papillae) and so does blk_infill_graded_tpu_friction_face, but no knurl or raised-cross-hatch insert brick is in the library; this card's value is the printed µ table and the replaceable-insert format. Matte and Kwok is cited only as the second source here that quantifies friction against FDM-printed PLA and TPU surfaces (their model needs as few as nine data points and cuts soft-gripper tip prediction error from 16.1 to 2.8 percent); it is a cable-on-surface friction study, not a gripper pad. bio_scale_mm is NOT from any source: no organism is measured in these papers, so 8-15 mm is my stand-in for a primate finger-pulp contact patch and needs verification before promotion. print_scale_mm is also proposed, because Suder gives no insert dimensions: three inserts on a jaw that itself weighs 10.5 g for a 16 mm-stroke pneumatic gripper implies roughly a 10-45 mm pad segment. Two doubts worth carrying: the softer elastomer (TPE 88) gripped LESS than the harder TPU 30D against steel, so softness is not a monotone proxy for friction and the seed's 'TPU 85A' assumption needs testing per substrate; and mu for the PLA baseline fell as grip rose (0.21 to 0.15), so a single mu cannot be quoted for a template.
