---
id: blk_beach_shell_fingertip_rubbing_grain
name: Beach-shell fingertip rubbing grain stripping
organism: Homo sapiens (opposed fingertip digital pulp pads; the paper's beach-shell
  pick-up analogy)
structure: 'Two opposed soft pads that hold a small object between them: a GelSight
  Mini visual-tactile sensor on one fingertip and a plain replaceable soft dummy pad
  on the other, both carried on fingers with their own linear and rotary travel. The
  pair is mounted on a parallel Weiss WSG 32 jaw, giving the assembly five degrees
  of freedom.'
function: It clears grains trapped between the pad and a freshly retrieved object
  so the sensor reads the object's own shape instead of the debris coating it - the
  paper's own image is picking a shell off a beach and rubbing the sand off between
  the fingertips before classifying it.
mechanism: A tactile-reactive MPC loop drives the grip width until the measured contact
  area reaches a set point and its rate of change goes to zero, so the grasp is firm
  enough not to drop the object and loose enough that the rubbing stroke stays feasible.
  The per-finger linear actuators then reciprocate with a stroke amplitude taken as
  a linear function of the gripping width (a and b tuned per object size), and below
  an unstated object diameter the rotary servo retracts inward so the object cannot
  fall out. The authors report singulation and classification success up to 94.3%
  for spherical objects in a bed of rice over 15 trials per object.
bio_scale_mm:
- 10.0
- 20.0
print_scale_mm:
- 12.0
- 25.0
fdm_evidence: []
other_print_evidence:
- Finger arms carrying the opposed rubbing pads, PLA, process stated only as '3D printing',
  Zhou et al. 2024 (arXiv:2408.00610)
actuation:
- servo
- host_jaw
- passive
- other
parameters:
- name: rubbing stroke gain a on grip width
  min: null
  max: null
  unit: null
  note: stroke range is stated to be linear in gripping width; the tuned coefficient
    was lost in extraction
- name: rubbing stroke offset b
  min: null
  max: null
  unit: mm
  note: value stripped; sets the minimum stroke for small objects
- name: inward retract angle for small objects
  min: null
  max: null
  unit: deg
  note: a fixed angle is applied below an unstated diameter to stop the object falling
    out
- name: tactile-MPC sample rate
  min: 0.0167
  max: 0.0167
  unit: Hz
  note: printed as 1/60 Hz in the source's Table I; the parameter's label did not
    survive extraction
- name: contact-area set point
  min: null
  max: null
  unit: mm^2
  note: the feedback variable of the grasp loop; numeric set point stripped
- name: pad face diameter
  min: 10
  max: 20
  unit: mm
  note: proposed for a printed TPU rubbing pad; source gives no pad dimension
- name: pad durometer class
  min: null
  max: null
  unit: Shore A
  note: described only as a soft pad offering compliance for small objects
- name: grain size of the medium worked
  min: null
  max: null
  unit: mm
  note: rice grains; the dimension was stripped, so a template should sweep 2-8 mm
    grains
references:
- doi: null
  arxiv: '2408.00610'
  title: In-Hand Singulation and Scooping Manipulation with a 5 DOF Tactile Gripper
  year: 2024
  resolved: true
tags:
- clean
- brush
- grasp
- capture
confidence: 0.62
status: rejected
restricted: false
notes: 'Overlaps blk_fingertip_rubbing_granular_stripping (same mechanism, already
  promoted there) and sits next to blk_paired_finger_pad_rubbing_palpation and blk_rubbing_palpation_rake_pad.
  This reference is still worth logging because it is the only one in this batch that
  shows the rubbing stroke as a printed machine with a control law: stroke proportional
  to grip width, contact-area set point, inward retract for small items. Two take-aways
  for bricks: (a) a plain replaceable soft pad opposite the sensing pad is enough,
  so a TPU pad brick pairs directly with pad_pocket or a sensorised dome without needing
  sensors on both jaws; (b) the rubbing brick''s value depends on the host gripper
  supplying a small oscillatory stroke, so its confidence is limited by actuation
  rather than printability - the pad itself prints easily in TPU, hence 0.62 rather
  than lower. No organism dimension is reported by the source, so bio_scale_mm is
  the human distal pulp pad taken as the functional unit. Only one hit was available
  for this seed and no further searching was possible.'
provenance:
  query: singulation scooping tactile
  seed: f01
  source: arxiv
  worker: f01
  batch: 2
---

# Beach-shell fingertip rubbing grain stripping

Organism: Homo sapiens (opposed fingertip digital pulp pads; the paper's beach-shell pick-up analogy).

Structure. Two opposed soft pads that hold a small object between them: a GelSight Mini visual-tactile sensor on one fingertip and a plain replaceable soft dummy pad on the other, both carried on fingers with their own linear and rotary travel. The pair is mounted on a parallel Weiss WSG 32 jaw, giving the assembly five degrees of freedom.

Function. It clears grains trapped between the pad and a freshly retrieved object so the sensor reads the object's own shape instead of the debris coating it - the paper's own image is picking a shell off a beach and rubbing the sand off between the fingertips before classifying it.

Mechanism. A tactile-reactive MPC loop drives the grip width until the measured contact area reaches a set point and its rate of change goes to zero, so the grasp is firm enough not to drop the object and loose enough that the rubbing stroke stays feasible. The per-finger linear actuators then reciprocate with a stroke amplitude taken as a linear function of the gripping width (a and b tuned per object size), and below an unstated object diameter the rotary servo retracts inward so the object cannot fall out. The authors report singulation and classification success up to 94.3% for spherical objects in a bed of rice over 15 trials per object.

Scale: organism 10 to 20 mm; proposed brick 12 to 25 mm.

Other print evidence (not FDM):
- Finger arms carrying the opposed rubbing pads, PLA, process stated only as '3D printing', Zhou et al. 2024 (arXiv:2408.00610)

References:
- In-Hand Singulation and Scooping Manipulation with a 5 DOF Tactile Gripper (2024), arXiv:2408.00610

Notes. Overlaps blk_fingertip_rubbing_granular_stripping (same mechanism, already promoted there) and sits next to blk_paired_finger_pad_rubbing_palpation and blk_rubbing_palpation_rake_pad. This reference is still worth logging because it is the only one in this batch that shows the rubbing stroke as a printed machine with a control law: stroke proportional to grip width, contact-area set point, inward retract for small items. Two take-aways for bricks: (a) a plain replaceable soft pad opposite the sensing pad is enough, so a TPU pad brick pairs directly with pad_pocket or a sensorised dome without needing sensors on both jaws; (b) the rubbing brick's value depends on the host gripper supplying a small oscillatory stroke, so its confidence is limited by actuation rather than printability - the pad itself prints easily in TPU, hence 0.62 rather than lower. No organism dimension is reported by the source, so bio_scale_mm is the human distal pulp pad taken as the functional unit. Only one hit was available for this seed and no further searching was possible.
