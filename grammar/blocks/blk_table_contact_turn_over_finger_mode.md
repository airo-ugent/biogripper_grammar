---
id: blk_table_contact_turn_over_finger_mode
name: Table-contact turn-over finger mode
organism: Homo sapiens (a finger-and-thumb lift of a thin item off a flat surface);
  the source states no biological model, only that the modes switch on contacting
  a table
structure: 'Two morphologically different fingers share one actuator on a carrier
  that can pivot: a thin leading-edge lifting finger that works under a lying object
  and a holding finger that comes down on top of it. Reaching the flat surface stops
  the carrier''s forward travel.'
function: It picks items a parallel jaw cannot, down to 0.05 mm thick and 0.007 g
  light, off a table by peeling them up rather than pinching them. The second finger's
  small downward force stops the lifted item flicking out of the gripper.
mechanism: With nothing contacted, the single actuator gives ordinary parallel grasping.
  When the carrier meets the table its advance is blocked, so continued actuator motion
  rotates the finger pair into the turn-over geometry and the lift finger's edge slides
  under the object while the other finger loads it from above. The mode is therefore
  chosen by a mechanical event at the tool rather than by a sensor or a command.
bio_scale_mm:
- 0.05
- 20.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
- passive
parameters:
- name: thinnest object picked from a surface
  min: 0.05
  max: null
  unit: mm
  note: the source's lower bound, below the pinch limit of a parallel jaw - this is
    the spec a printed lift lip has to beat
- name: lightest object picked
  min: null
  max: 0.007
  unit: g
  note: source's lower mass bound; sets how gently the holding finger must land
- name: grasping modes from one actuator
  min: 2
  max: 2
  unit: count
  note: parallel-grip and turn-over, switched by surface contact
- name: fingers with different structures
  min: 2
  max: 2
  unit: count
  note: one lifts from below, one holds from above; asymmetric finger geometry is
    the design, not a variant
- name: mode-switch trigger
  min: null
  max: null
  unit: mm
  note: trigger is contact with a flat surface such as a table; the approach clearance
    at which it fires is not in the abstract
- name: lift-finger leading-edge thickness
  min: null
  max: 0.5
  unit: mm
  note: not reported by the source; 0.5 mm is what I would template in PETG or PLA
    - TPU would deflect instead of wedging
references:
- doi: 10.1109/lra.2021.3083243
  arxiv: '2106.09957'
  title: Variable-Grasping-Mode Gripper With Different Finger Structures For Grasping
    Small-Sized Items
  year: 2021
  resolved: true
tags:
- grasp
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: functionally the same job as blk_thumb_index_snap_pinch_for_limp_sheets,
  blk_thumb_index_snap_pinch_fabric_cusp_grasp and blk_nail_backed_slanted_peeling_lip
  (lifting limp films and sheets); those are biological fingertip/nail structures
  and mostly passive, so what this card adds is a single-servo, sensorless mode switch
  triggered by the workpiece surface - directly relevant to lifting a cloth, sponge
  sheet or label off a bench for the cleaning task. Suggest a fingertip brick: an
  asymmetric pair, one thin wedge lip plus one soft-faced holder, on a carrier that
  can only rotate once its slide is stopped. No organism size in the source, so bio_scale_mm
  0.05-20 mm mixes the source''s own 0.05 mm object thickness with my 20 mm estimate
  of the fingertip-and-object contact unit; print_scale_mm 40-90 mm is the printed
  fingertip pair, kept small because the whole point is picking millimetre-scale parts.
  No printing statement in the abstract, so both evidence lists are empty. Abstract
  only for this hit (no text_file) - finger geometry, masses and the trigger clearance
  need the full text; good candidate for the full-text follow-up class.'
provenance:
  query: single actuator gripper
  seed: k004
  source: arxiv
  worker: k004
  batch: 2
---

# Table-contact turn-over finger mode

Organism: Homo sapiens (a finger-and-thumb lift of a thin item off a flat surface); the source states no biological model, only that the modes switch on contacting a table.

Structure. Two morphologically different fingers share one actuator on a carrier that can pivot: a thin leading-edge lifting finger that works under a lying object and a holding finger that comes down on top of it. Reaching the flat surface stops the carrier's forward travel.

Function. It picks items a parallel jaw cannot, down to 0.05 mm thick and 0.007 g light, off a table by peeling them up rather than pinching them. The second finger's small downward force stops the lifted item flicking out of the gripper.

Mechanism. With nothing contacted, the single actuator gives ordinary parallel grasping. When the carrier meets the table its advance is blocked, so continued actuator motion rotates the finger pair into the turn-over geometry and the lift finger's edge slides under the object while the other finger loads it from above. The mode is therefore chosen by a mechanical event at the tool rather than by a sensor or a command.

Scale: organism 0.05 to 20 mm; proposed brick 40 to 90 mm.

References:
- Variable-Grasping-Mode Gripper With Different Finger Structures For Grasping Small-Sized Items (2021), doi:10.1109/lra.2021.3083243

Notes. OVERLAP: functionally the same job as blk_thumb_index_snap_pinch_for_limp_sheets, blk_thumb_index_snap_pinch_fabric_cusp_grasp and blk_nail_backed_slanted_peeling_lip (lifting limp films and sheets); those are biological fingertip/nail structures and mostly passive, so what this card adds is a single-servo, sensorless mode switch triggered by the workpiece surface - directly relevant to lifting a cloth, sponge sheet or label off a bench for the cleaning task. Suggest a fingertip brick: an asymmetric pair, one thin wedge lip plus one soft-faced holder, on a carrier that can only rotate once its slide is stopped. No organism size in the source, so bio_scale_mm 0.05-20 mm mixes the source's own 0.05 mm object thickness with my 20 mm estimate of the fingertip-and-object contact unit; print_scale_mm 40-90 mm is the printed fingertip pair, kept small because the whole point is picking millimetre-scale parts. No printing statement in the abstract, so both evidence lists are empty. Abstract only for this hit (no text_file) - finger geometry, masses and the trigger clearance need the full text; good candidate for the full-text follow-up class.
