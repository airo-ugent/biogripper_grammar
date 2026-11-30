---
id: blk_printed_soft_friction_jaw_insert
name: Printed soft friction jaw insert
organism: None reported (tribology of printed gripping inserts; no organism in any
  source read)
structure: 'A replaceable soft facing for the inner surface of a rigid printed jaw:
  a compliant or semi-crystalline polymer printed with a chosen surface shape (the
  tested parts differ only in surface geometry) and an internal infill pattern, then
  fitted to the jaw so the gripping interface is a consumable rather than part of
  the structure.'
function: No animal function is claimed. For the gripper it stops a smooth heavy object
  sliding out of rigid printed jaws mid-cycle, which is the exact practical failure
  that motivated one source, and it lets the same jaw body run high-grip for holding
  cloth or low-grip for strokes that must shear rather than stick.
mechanism: 'Two dials, material and structure. A soft insert raises real contact area
  and interlocks mechanically with the counterpart where hard PLA slips on steel.
  Infill then sets the support stiffness under the contact asperities: TPU 60A at
  full infill gave the highest dry coefficient of friction but wore substantially,
  while TPU 95A gripped less and resisted wear, and a 30 percent hexagonal-infill
  PETG insert showed uneven groove depth, ridge tearing and fluctuating friction as
  the contact crossed its internal cells, where bulk polypropylene deformed steadily.
  So grip and wear trade off against each other and against infill, and the print
  architecture is visible at the contact patch.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence:
- FDM-printed PETG robotic gripping inserts with 30 percent hexagonal infill, scratch-tested
  against bulk polypropylene inserts, Păduraru et al. 2026
- FDM-printed plastic specimens (PETG, PLA, PLA with aluminium, ABS and two TPUs)
  dry-slid against C45 alloy steel on a CETR UMT-2 tribometer, with SLA resin specimens
  as the non-FDM comparison, Brăileanu et al. 2023
other_print_evidence:
- Two 3D printed flexible insert surface shapes in TPU 30D and TPE 88 added to PLA
  robot jaws to stop a steel manipulated object slipping, measured with an industrial
  robot and force sensor and then run on a collaborative robot working cycle, Suder
  et al. 2021 (the abstract says only '3D printed'; no process word, so it is not
  in fdm_evidence although the named materials are filament grades)
- 3D printed TPU 60A and TPU 95A friction coupons, at several infill percentages,
  run dry in air against cardboard packaging as transmission-belt friction material
  for pharmaceutical manipulators, Stoica et al. 2025 (process not named in the abstract)
actuation:
- passive
- host_jaw
parameters:
- name: insert hardness
  min: 60
  max: 95
  unit: Shore A
  note: TPU 60A grips most and wears most, TPU 95A grips less and lasts; Suder's TPU
    30D is a Shore D figure and their TPE 88 a Shore A figure, so do not average across
    scales
- name: infill percentage
  min: 30
  max: 100
  unit: '%'
  note: 30 percent hexagonal in the PETG insert study; 100 percent was the highest-friction
    setting for TPU 60A in the belt study
- name: infill topology
  min: null
  max: null
  unit: null
  note: hexagonal tested; the library's graded-face card used gyroid, so topology
    is an open sweep and is the load-bearing variable under a wiping shear
- name: insert surface shape variants
  min: 2
  max: 2
  unit: shapes
  note: Suder 2021 compares two surface shapes of the same insert in the same materials;
    the geometry itself is not in the abstract and is the number worth recovering
- name: contact normal or scratch load
  min: 5
  max: 100
  unit: N
  note: progressive scratch band for the printed PETG inserts, 150 N for bulk polypropylene;
    a wiping pad runs nearer the bottom of this range
- name: counterpart material pairing
  min: null
  max: null
  unit: null
  note: 'steel object (Suder), C45 steel (Brăileanu), cardboard packaging (Stoica),
    bulk PP insert (Paduraru): the pair sets the friction, so specify the counterpart
    in the template, not just the insert'
- name: coefficient of friction of the insert face
  min: null
  max: null
  unit: '-'
  note: no numeric CoF reaches any abstract in this seed; for the TPU infill trend
    the library already has 0.371 to 1.174 versus steel in blk_infill_graded_tpu_friction_face,
    which should be merged with this card rather than duplicated
- name: insert thickness
  min: null
  max: null
  unit: mm
  note: not reported; sized by the jaw pocket and by the minimum free-standing wall,
    and it is the parameter that decides whether the insert is printed separately
    and pushed in or printed onto the jaw
references:
- doi: 10.17973/mmsj.2021_12_2021127
  arxiv: null
  title: ANALYSIS OF INCREASING THE FRICTION FORCE OF THE ROBOT JAWS BY ADDING 3D
    PRINTED FLEXIBLE INSERTS
  year: 2021
  resolved: true
- doi: 10.3390/coatings15010084
  arxiv: null
  title: Experimental Research on the Tribological Behavior of Plastic Materials with
    Friction Properties, with Applications to Manipulators in the Pharmaceutical Industry
  year: 2025
  resolved: true
- doi: 10.3390/polym18070891
  arxiv: null
  title: Tribomechanical Behaviour and Elasto-Plastic Contact Response of 3D-Printed
    Versus Conventional Polymer Inserts in Robotic Gripping Interfaces
  year: 2026
  resolved: true
- doi: 10.37358/mp.23.3.5675
  arxiv: null
  title: Comparative Examination of Friction Between Additive Manufactured Plastics
    and Steel Surface
  year: 2023
  resolved: true
tags:
- grasp
- adhere
- wipe
- clean
- lock
confidence: 0.85
status: merged
restricted: false
notes: 'Overlap: heavy and deliberate. blk_infill_graded_tpu_friction_face (bricks.json:6194,
  merged into pad_plain) already owns the infill-density dial and carries the only
  measured CoF-versus-slicer-parameter data in the library (1.174 to 0.371, 98A TPU,
  gyroid 10-100 percent), so the curator should merge my hardness-versus-wear and
  counterpart-pairing rows into that card rather than open a brick. Also overlaps
  pad_plain''s sources blk_tpu_fingertip_cap_over_rigid_link and blk_printed_foam_tpu_pad_with_taped_friction,
  blk_foamed_tpu_stable_friction_wiping_skin (:5816), blk_elastomeric_phalanx_friction_pad
  (:5588) and blk_latch_slip_threshold_from_friction_pairing (:2642). What is new
  here is the insert as a replaceable part on a jaw, a field failure (a steel part
  slipping in printed PLA jaws during a cobot working cycle) fixed exactly that way,
  and the grip-versus-wear trade across durometer, which the graded-face card does
  not cover. Doubt: every source here was read as an abstract, so no insert geometry,
  CoF value or wear rate is available and the parameters are mostly null or scale-mismatched;
  the missing micro-pattern geometry is what the Martoredjo 2019 fingertip hit would
  have supplied if it had carried an identifier. All measurements are dry against
  steel, cardboard or polypropylene, not against tile, glass or a wet microfibre cloth,
  which is what this gripper actually meets. bio_scale_mm is [0,0] for want of an
  organism; print_scale_mm 30-90 mm is my proposal for a jaw facing. No embedded instructions
  found; no full text was readable for this seed.'
provenance:
  query: TPU microstructured pad friction 3D printed gripper
  seed: g009
  source: s2
  worker: g009
  batch: 3
---

# Printed soft friction jaw insert

Organism: None reported (tribology of printed gripping inserts; no organism in any source read).

Structure. A replaceable soft facing for the inner surface of a rigid printed jaw: a compliant or semi-crystalline polymer printed with a chosen surface shape (the tested parts differ only in surface geometry) and an internal infill pattern, then fitted to the jaw so the gripping interface is a consumable rather than part of the structure.

Function. No animal function is claimed. For the gripper it stops a smooth heavy object sliding out of rigid printed jaws mid-cycle, which is the exact practical failure that motivated one source, and it lets the same jaw body run high-grip for holding cloth or low-grip for strokes that must shear rather than stick.

Mechanism. Two dials, material and structure. A soft insert raises real contact area and interlocks mechanically with the counterpart where hard PLA slips on steel. Infill then sets the support stiffness under the contact asperities: TPU 60A at full infill gave the highest dry coefficient of friction but wore substantially, while TPU 95A gripped less and resisted wear, and a 30 percent hexagonal-infill PETG insert showed uneven groove depth, ridge tearing and fluctuating friction as the contact crossed its internal cells, where bulk polypropylene deformed steadily. So grip and wear trade off against each other and against infill, and the print architecture is visible at the contact patch.

Scale: organism 0 to 0 mm; proposed brick 30 to 90 mm.

FDM evidence:
- FDM-printed PETG robotic gripping inserts with 30 percent hexagonal infill, scratch-tested against bulk polypropylene inserts, Păduraru et al. 2026
- FDM-printed plastic specimens (PETG, PLA, PLA with aluminium, ABS and two TPUs) dry-slid against C45 alloy steel on a CETR UMT-2 tribometer, with SLA resin specimens as the non-FDM comparison, Brăileanu et al. 2023

Other print evidence (not FDM):
- Two 3D printed flexible insert surface shapes in TPU 30D and TPE 88 added to PLA robot jaws to stop a steel manipulated object slipping, measured with an industrial robot and force sensor and then run on a collaborative robot working cycle, Suder et al. 2021 (the abstract says only '3D printed'; no process word, so it is not in fdm_evidence although the named materials are filament grades)
- 3D printed TPU 60A and TPU 95A friction coupons, at several infill percentages, run dry in air against cardboard packaging as transmission-belt friction material for pharmaceutical manipulators, Stoica et al. 2025 (process not named in the abstract)

References:
- ANALYSIS OF INCREASING THE FRICTION FORCE OF THE ROBOT JAWS BY ADDING 3D PRINTED FLEXIBLE INSERTS (2021), doi:10.17973/mmsj.2021_12_2021127
- Experimental Research on the Tribological Behavior of Plastic Materials with Friction Properties, with Applications to Manipulators in the Pharmaceutical Industry (2025), doi:10.3390/coatings15010084
- Tribomechanical Behaviour and Elasto-Plastic Contact Response of 3D-Printed Versus Conventional Polymer Inserts in Robotic Gripping Interfaces (2026), doi:10.3390/polym18070891
- Comparative Examination of Friction Between Additive Manufactured Plastics and Steel Surface (2023), doi:10.37358/mp.23.3.5675

Notes. Overlap: heavy and deliberate. blk_infill_graded_tpu_friction_face (bricks.json:6194, merged into pad_plain) already owns the infill-density dial and carries the only measured CoF-versus-slicer-parameter data in the library (1.174 to 0.371, 98A TPU, gyroid 10-100 percent), so the curator should merge my hardness-versus-wear and counterpart-pairing rows into that card rather than open a brick. Also overlaps pad_plain's sources blk_tpu_fingertip_cap_over_rigid_link and blk_printed_foam_tpu_pad_with_taped_friction, blk_foamed_tpu_stable_friction_wiping_skin (:5816), blk_elastomeric_phalanx_friction_pad (:5588) and blk_latch_slip_threshold_from_friction_pairing (:2642). What is new here is the insert as a replaceable part on a jaw, a field failure (a steel part slipping in printed PLA jaws during a cobot working cycle) fixed exactly that way, and the grip-versus-wear trade across durometer, which the graded-face card does not cover. Doubt: every source here was read as an abstract, so no insert geometry, CoF value or wear rate is available and the parameters are mostly null or scale-mismatched; the missing micro-pattern geometry is what the Martoredjo 2019 fingertip hit would have supplied if it had carried an identifier. All measurements are dry against steel, cardboard or polypropylene, not against tile, glass or a wet microfibre cloth, which is what this gripper actually meets. bio_scale_mm is [0,0] for want of an organism; print_scale_mm 30-90 mm is my proposal for a jaw facing. No embedded instructions found; no full text was readable for this seed.
