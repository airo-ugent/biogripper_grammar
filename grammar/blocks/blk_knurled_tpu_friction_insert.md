---
id: blk_knurled_tpu_friction_insert
name: Knurled TPU friction insert
organism: none (replaceable soft insert press-fitted into a hard printed robotic gripper
  jaw)
structure: 'Three soft-filament inserts seated in slots of a light, topology-optimised
  PLA jaw, made in two surface forms: a smooth face and a knurled face. The inserts
  are separate printed parts sized so a worn one is pushed out and a new one pushed
  in, and the modified jaw weighed only 0.35 g more than the original (10.15 g to
  10.5 g).'
function: Raises the tangential force a jaw can transmit on a smooth steel motor casing
  without raising the gripping force, which is what stopped a 273 g DC motor sliding
  out during the robot's working cycle. On a YuMi the knurled TPU 30D jaws held the
  part for 500 cycles with no slip at all.
mechanism: 'Two effects add up: the elastomer conforms to the curved casing so the
  real contact area grows, and the knurl ridges interlock mechanically with the counterface.
  Together they lift the coefficient of shear friction from 0.15-0.21 for plain PLA
  to 0.69-0.79, and uniquely the knurled TPU value stays high or rises with gripping
  force where plain PLA falls off. Since the coefficient is load-dependent, a brick
  has to be read at its working gripping force rather than as a material constant.'
bio_scale_mm:
- 5.0
- 20.0
print_scale_mm:
- 10.0
- 30.0
fdm_evidence:
- Smooth and knurled jaw inserts in TPU 30D (Fiberlogy FiberFlex 30D) and TPE 88 (RubberJet),
  Original Prusa i3 MK3S with Flexion flexible-filament extruder, 1.75 mm filament,
  0.4 mm nozzle, 0.2 mm layer, 100% infill, 2 perimeters, 210 C nozzle / 60 C bed,
  Suder 2021
- PLA jaw (Prusament PLA) printed on the same machine with the standard extruder,
  215 C nozzle, Suder 2021
other_print_evidence: []
actuation:
- passive
- host_jaw
- pneumatic
parameters:
- name: insert_surface_form
  min: 0
  max: 1
  unit: smooth|knurled
  note: two levels tested; knurl beat smooth on both elastomers at every load (Suder
    2021)
- name: shear_friction_coefficient
  min: 0.15
  max: 0.79
  unit: '-'
  note: plain PLA 0.21/0.17/0.15; knurled TPU 30D 0.72/0.69/0.79; smooth TPU 30D 0.61/0.46/0.60;
    knurled TPE 88 0.51/0.35/0.31; smooth TPE 88 0.39/0.34/0.25 at 15/35/50 N per
    jaw (Suder 2021)
- name: pull_out_force
  min: 6.4
  max: 78.56
  unit: N
  note: 6.40 to 78.56 N across the five jaw variants at 15, 35 and 50 N gripping force;
    knurled TPU 30D gave 21.48/48.10/78.56 N, i.e. +236%/+311%/+411% over the original
    PLA jaw (Suder 2021)
- name: gripping_force_per_jaw
  min: 15
  max: 50
  unit: N
  note: set by pneumatic gripper pressure 0.3/0.6/0.8 MPa; pull speed 10 mm/s (Suder
    2021)
- name: layer_height
  min: 0.2
  max: 0.2
  unit: mm
  note: with 0.4 mm nozzle and 2 perimeters, 100% infill, so relief is set by the
    knurl geometry, not by the raster (Suder 2021)
- name: insert_mass_budget
  min: 0.35
  max: 0.35
  unit: g
  note: added mass per jaw; the whole 2-jaw budget was 24 g on a 500 g-capable cobot,
    so a friction facing has to stay near skin mass (Suder 2021)
- name: elastomer_hardness
  min: 88
  max: 300
  unit: Shore (A 88 | D 30)
  note: 'the two filaments as named: TPE 88 (Shore 88A) and TPU 30D (Shore 30D); the
    stiffer TPU 30D won at every load (Suder 2021)'
- name: insert_count_per_jaw
  min: 3
  max: 3
  unit: count
  note: three discrete inserts per jaw, replaceable individually (Suder 2021)
references:
- doi: 10.17973/mmsj.2021_12_2021127
  arxiv: null
  title: ANALYSIS OF INCREASING THE FRICTION FORCE OF THE ROBOT JAWS BY ADDING 3D
    PRINTED FLEXIBLE INSERTS
  year: 2021
  resolved: true
tags:
- grasp
- lock
- conform
- adhere
confidence: 0.9
status: merged
restricted: false
notes: 'OVERLAP: pad_tread (blk_knurled_tpu_friction_insert_face and blk_printed_soft_friction_jaw_insert)
  already carries this mechanism - that brick''s biology line cites FFF knurled inserts
  in a PLA jaw, which is this same paper, so the card''s value is the measured tables
  rather than a new idea. It is also the friction half of pad_plain blk_printed_tpu_pad_over_pla_jaw
  and of the flexure mount blk_tpu_pin_push_fit_finger_mount. NEW PARAMETERS the existing
  brick does not record: full mu and pull-out-force tables for four insert variants
  (knurl vs smooth x TPU 30D vs TPE 88), the finding that the softer TPE 88 is the
  WORST elastomer (+65% to +140% only) so hardness should not be minimised on a friction
  face, the load dependence of mu (plain PLA falls 0.21 to 0.15 with load, knurled
  TPU stays 0.69-0.79), and a hard 0.35 g mass budget per jaw. SCALES: bio_scale_mm
  is a placeholder - no organism, and the paper gives no insert dimensions (only the
  10.15 g / 10.5 g jaw masses and the Festo HGPT parallel gripper); print_scale_mm
  10-30 mm follows pad_tread length_mm 10-40 mm. Doubt: the counterface is a clean
  painted steel motor shell, and the paper does not test a wet, soapy or debris-covered
  surface, which is the real condition for a cleaning gripper.'
provenance:
  query: TPU friction coefficient 3D printed
  seed: rg031a
  source: openalex
  worker: rg031a
  batch: 4
---

# Knurled TPU friction insert

Organism: none (replaceable soft insert press-fitted into a hard printed robotic gripper jaw).

Structure. Three soft-filament inserts seated in slots of a light, topology-optimised PLA jaw, made in two surface forms: a smooth face and a knurled face. The inserts are separate printed parts sized so a worn one is pushed out and a new one pushed in, and the modified jaw weighed only 0.35 g more than the original (10.15 g to 10.5 g).

Function. Raises the tangential force a jaw can transmit on a smooth steel motor casing without raising the gripping force, which is what stopped a 273 g DC motor sliding out during the robot's working cycle. On a YuMi the knurled TPU 30D jaws held the part for 500 cycles with no slip at all.

Mechanism. Two effects add up: the elastomer conforms to the curved casing so the real contact area grows, and the knurl ridges interlock mechanically with the counterface. Together they lift the coefficient of shear friction from 0.15-0.21 for plain PLA to 0.69-0.79, and uniquely the knurled TPU value stays high or rises with gripping force where plain PLA falls off. Since the coefficient is load-dependent, a brick has to be read at its working gripping force rather than as a material constant.

Scale: organism 5 to 20 mm; proposed brick 10 to 30 mm.

FDM evidence:
- Smooth and knurled jaw inserts in TPU 30D (Fiberlogy FiberFlex 30D) and TPE 88 (RubberJet), Original Prusa i3 MK3S with Flexion flexible-filament extruder, 1.75 mm filament, 0.4 mm nozzle, 0.2 mm layer, 100% infill, 2 perimeters, 210 C nozzle / 60 C bed, Suder 2021
- PLA jaw (Prusament PLA) printed on the same machine with the standard extruder, 215 C nozzle, Suder 2021

References:
- ANALYSIS OF INCREASING THE FRICTION FORCE OF THE ROBOT JAWS BY ADDING 3D PRINTED FLEXIBLE INSERTS (2021), doi:10.17973/mmsj.2021_12_2021127

Notes. OVERLAP: pad_tread (blk_knurled_tpu_friction_insert_face and blk_printed_soft_friction_jaw_insert) already carries this mechanism - that brick's biology line cites FFF knurled inserts in a PLA jaw, which is this same paper, so the card's value is the measured tables rather than a new idea. It is also the friction half of pad_plain blk_printed_tpu_pad_over_pla_jaw and of the flexure mount blk_tpu_pin_push_fit_finger_mount. NEW PARAMETERS the existing brick does not record: full mu and pull-out-force tables for four insert variants (knurl vs smooth x TPU 30D vs TPE 88), the finding that the softer TPE 88 is the WORST elastomer (+65% to +140% only) so hardness should not be minimised on a friction face, the load dependence of mu (plain PLA falls 0.21 to 0.15 with load, knurled TPU stays 0.69-0.79), and a hard 0.35 g mass budget per jaw. SCALES: bio_scale_mm is a placeholder - no organism, and the paper gives no insert dimensions (only the 10.15 g / 10.5 g jaw masses and the Festo HGPT parallel gripper); print_scale_mm 10-30 mm follows pad_tread length_mm 10-40 mm. Doubt: the counterface is a clean painted steel motor shell, and the paper does not test a wet, soapy or debris-covered surface, which is the real condition for a cleaning gripper.
