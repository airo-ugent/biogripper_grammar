---
id: blk_tpu_expansion_pin_push_fit_mount
name: TPU expansion-pin push-fit mount
organism: None - engineered compliant interference fit between a soft printed part
  and a rigid one
structure: Every TPU element - joints, tendons, pads - carries integral pins that
  drop into matching slots printed in the PLA links and base. The pins expand inside
  the slot to clamp it, and 3 mm of pin is left proud of the PLA face as a grip for
  pliers.
function: It replaces screws, heat-set inserts and dowel pins, holding a soft elastomeric
  element against a rigid link so a joint, tendon or fingertip pad can be pulled out
  and swapped in a few minutes; the whole gripper assembles in under 10 minutes with
  a hammer, pliers and a screwdriver.
mechanism: 'Retention is elastic: the compliant pin deflects on insertion and springs
  back inside the printed slot, so pull-out and shear are carried by interference
  and friction, not by a thread engaged in soft material. Because both halves are
  printed, the interference is set by slicer clearance, which is why the same print
  can be made tight or releasable. The protruding pin doubles as a strain-relief handle
  and a visual seat check, and the joints survived 86,575 curl cycles with the push-fit
  still serviceable.'
bio_scale_mm:
- 3.0
- 3.0
print_scale_mm:
- 3.0
- 20.0
fdm_evidence:
- TPU push-fit pins into PLA slots on all 10 TPU and 9 PLA parts, Amazon Basics TPU
  and PLA, Prusa i3 MK3S, Zhou & Spiers 2023
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pin_protrusion
  min: 3
  max: 3
  unit: mm
  note: as designed, so flat-nose pliers can grip and pull the element out
- name: pin_length_engaged
  min: null
  max: null
  unit: mm
  note: not stated; the engaged length that sets pull-out resistance
- name: slot_clearance
  min: null
  max: null
  unit: mm
  note: not stated; a template must sweep this empirically since the interference
    is created by slicer sizing of a printed slot
- name: pins_per_part
  min: null
  max: null
  unit: count
  note: not stated
- name: assembly_time
  min: 10
  max: 10
  unit: minutes
  note: whole gripper with a hammer and pliers; single-part replacement is a few minutes
references:
- doi: null
  arxiv: '2305.17029'
  title: 'InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements
    and Minimal Assembly Time'
  year: 2023
  resolved: true
tags:
- lock
confidence: 0.75
status: verified
restricted: false
notes: 'A mount/assembly brick rather than a grasp brick: it is the screw-free way
  to swap a soft TPU fingertip or flexure onto a rigid PLA link, which is what the
  library needs to make tips interchangeable. Overlaps blk_t_slot_extender_with_keyed_lock
  (printed keyed fastener, same intent) and the `mount` family (dg2f_tip, iso50, rm49,
  rq85_finger), and is mechanically a relative of blk_compliant_tpu_jointless_latch_striker
  and blk_knotted_fibre_pop_rivet_leaf_anchor (compliant snap retention). No organism,
  so bio_scale_mm is the only reported push-fit dimension (3 mm proud pin) and print_scale_mm
  is my proposal of 3-20 mm for a pin-and-slot station. Doubt: no pin diameter, slot
  clearance, insertion force or pull-out strength is reported, and removal needs pliers,
  so this is a semi-permanent mount, not a per-cycle quick-change; cyclic engagement
  life is untested.'
provenance:
  query: TPU flexure
  seed: t002
  source: arxiv
  worker: t002
  batch: 2
---

# TPU expansion-pin push-fit mount

Organism: None - engineered compliant interference fit between a soft printed part and a rigid one.

Structure. Every TPU element - joints, tendons, pads - carries integral pins that drop into matching slots printed in the PLA links and base. The pins expand inside the slot to clamp it, and 3 mm of pin is left proud of the PLA face as a grip for pliers.

Function. It replaces screws, heat-set inserts and dowel pins, holding a soft elastomeric element against a rigid link so a joint, tendon or fingertip pad can be pulled out and swapped in a few minutes; the whole gripper assembles in under 10 minutes with a hammer, pliers and a screwdriver.

Mechanism. Retention is elastic: the compliant pin deflects on insertion and springs back inside the printed slot, so pull-out and shear are carried by interference and friction, not by a thread engaged in soft material. Because both halves are printed, the interference is set by slicer clearance, which is why the same print can be made tight or releasable. The protruding pin doubles as a strain-relief handle and a visual seat check, and the joints survived 86,575 curl cycles with the push-fit still serviceable.

Scale: organism 3 to 3 mm; proposed brick 3 to 20 mm.

FDM evidence:
- TPU push-fit pins into PLA slots on all 10 TPU and 9 PLA parts, Amazon Basics TPU and PLA, Prusa i3 MK3S, Zhou & Spiers 2023

References:
- InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements and Minimal Assembly Time (2023), arXiv:2305.17029

Notes. A mount/assembly brick rather than a grasp brick: it is the screw-free way to swap a soft TPU fingertip or flexure onto a rigid PLA link, which is what the library needs to make tips interchangeable. Overlaps blk_t_slot_extender_with_keyed_lock (printed keyed fastener, same intent) and the `mount` family (dg2f_tip, iso50, rm49, rq85_finger), and is mechanically a relative of blk_compliant_tpu_jointless_latch_striker and blk_knotted_fibre_pop_rivet_leaf_anchor (compliant snap retention). No organism, so bio_scale_mm is the only reported push-fit dimension (3 mm proud pin) and print_scale_mm is my proposal of 3-20 mm for a pin-and-slot station. Doubt: no pin diameter, slot clearance, insertion force or pull-out strength is reported, and removal needs pliers, so this is a semi-permanent mount, not a per-cycle quick-change; cyclic engagement life is untested.
