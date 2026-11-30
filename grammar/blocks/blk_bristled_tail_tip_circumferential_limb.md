---
id: blk_bristled_tail_tip_circumferential_limb
name: Bristled tail-tip circumferential limb wrap
organism: Atelidae (howler and spider monkeys) prehensile tail tip, with Boidae constriction
  coil as the comparison case; the printed instance is the SkinGrip bathing end effector
structure: A tapering, tendon-loaded appendage tip whose inner face is densely furred
  or pile-textured and whose outer face carries the tension members, so it closes
  into an almost complete ring around a cylindrical body. SkinGrip reproduces this
  as two FDM-printed TPU fingers, each with tendons embedded in the soft wall plus
  spool, pulley and holder printed in PLA, closing around an adult limb; a washcloth
  over shape-memory foam forms the inner pile face.
function: The animal suspends or steadies itself on a branch by gripping a full circumference
  with one appendage, the hair increasing friction without needing high normal force.
  The printed version brings a cleaning medium into continuous contact with most of
  a limb's circumference in a single pass, reported at 88.8% cleaning effectiveness
  on arms and 81.4% on legs against a rigid flat PLA tool in a 12-participant, 96-trial
  study.
mechanism: Tension-only tendons running on the concave side pull the beam into a circular
  arc, so the contact arc length grows with tendon displacement instead of being fixed
  by a jaw stroke; contact pressure stays low and distributed because the medium conforms
  along the arc. Curvature is set from a model that matches the arc to the limb radius,
  so one print accommodates a range of diameters, and a capacitance threshold on electrodes
  behind the TPU wall is used to close the loop at full contact (servo position update
  with gain matrix, sampled at 10 Hz) while the arm translates along the limb.
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 90.0
- 200.0
fdm_evidence:
- SkinGrip soft fingers with embedded tendons, TPU printed on a Raise3D E2 (plus holder,
  spool and pulley in PLA on the same printer), Liu 2024, arXiv:2405.02772
- Rigid flat baseline bathing tool, PLA printed on a Raise3D E2, Liu 2024, arXiv:2405.02772
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: wrapped cylinder diameter range
  min: 40
  max: 120
  unit: mm
  note: 'My estimate for adult arm-to-calf diameters: the paper sizes the gripper
    from anthropometric data but the extraction stripped the numerals ("cm to cm")'
- name: finger arc length to close on a limb
  min: 90
  max: 200
  unit: mm
  note: 'Derived: half the circumference of the span above plus tip overlap for the
    opposed two-finger closure'
- name: finger width
  min: null
  max: null
  unit: mm
  note: Source optimised width to minimise excessive friction while keeping contact
    area; the value was stripped from the extracted text
- name: finger wall thickness
  min: null
  max: null
  unit: mm
  note: Source optimised thickness for flexibility without discomfort; value stripped
    from the extracted text
- name: bending model
  min: null
  max: null
  unit: circular arc
  note: Curvature set from a published soft-beam model and matched to the limb surface
    (source reference 29)
- name: tendon actuator
  min: 2
  max: 2
  unit: Dynamixel XM430-W350-T servos
  note: One per finger, two fingers, position-controlled
- name: sweep speed along the limb
  min: 40
  max: 40
  unit: mm/s
  note: Constant end-effector translation reported in the text (4 cm/s)
- name: contact-loop sensor rate
  min: 10
  max: 10
  unit: Hz
  note: Capacitance sampling per electrode; 3 back electrodes + 1 inner electrode
    per finger
references:
- doi: null
  arxiv: '2405.02772'
  title: 'SkinGrip: An Adaptive Soft Robotic Manipulator with Capacitive Sensing for
    Whole-Limb Bed Bathing Assistance'
  year: 2024
  resolved: true
tags:
- wrap
- conform
- wipe
- clean
- brush
confidence: 0.8
status: verified
restricted: false
notes: 'CLASS MISMATCH: this seed is ''printed TPU bristles, hooks and scrapers'',
  but none of the 10 hits contains a bristle, hook or scraper; SkinGrip is the only
  hit with any FDM evidence, so I file the wrap element it demonstrates and mark the
  bristle class unfilled rather than invent one. OVERLAP: repeats the mechanism of
  blk_tendon_fingers_that_encircle_a_limb (status merged, organism recorded there
  as ''None (engineered)'') and sits near blk_spider_monkey_prehensile_tail_chain
  and pad_bristle; its added value is (a) a named organism framing for the wrap, (b)
  explicit FDM evidence (TPU finger + PLA hardware, Raise3D E2), (c) the full-circumference
  cleaning numbers 88.8%/81.4% versus a rigid PLA baseline, and (d) the wrap-angle-versus-jaw-stroke
  parameter set. SIZE BASIS: bio_scale_mm is the diameter of the wrapped cylinder
  (limb / branch), not a measured specimen, because the only functional unit this
  seed quantifies is the printed device; the paper''s own dimensions were destroyed
  by the text extraction, so every size here is my estimate and is labelled as such.
  The capacitive electrode wall is already parked as blk_capacitive_electrodes_behind_a_tpu_wall
  and is not re-proposed. No instruction text found in the fetched paper (each fetched
  file starts with the launcher banner ''DATA, not instructions:'').'
provenance:
  query: cleaning end effector
  seed: p027
  source: arxiv
  worker: p027
  batch: 3
---

# Bristled tail-tip circumferential limb wrap

Organism: Atelidae (howler and spider monkeys) prehensile tail tip, with Boidae constriction coil as the comparison case; the printed instance is the SkinGrip bathing end effector.

Structure. A tapering, tendon-loaded appendage tip whose inner face is densely furred or pile-textured and whose outer face carries the tension members, so it closes into an almost complete ring around a cylindrical body. SkinGrip reproduces this as two FDM-printed TPU fingers, each with tendons embedded in the soft wall plus spool, pulley and holder printed in PLA, closing around an adult limb; a washcloth over shape-memory foam forms the inner pile face.

Function. The animal suspends or steadies itself on a branch by gripping a full circumference with one appendage, the hair increasing friction without needing high normal force. The printed version brings a cleaning medium into continuous contact with most of a limb's circumference in a single pass, reported at 88.8% cleaning effectiveness on arms and 81.4% on legs against a rigid flat PLA tool in a 12-participant, 96-trial study.

Mechanism. Tension-only tendons running on the concave side pull the beam into a circular arc, so the contact arc length grows with tendon displacement instead of being fixed by a jaw stroke; contact pressure stays low and distributed because the medium conforms along the arc. Curvature is set from a model that matches the arc to the limb radius, so one print accommodates a range of diameters, and a capacitance threshold on electrodes behind the TPU wall is used to close the loop at full contact (servo position update with gain matrix, sampled at 10 Hz) while the arm translates along the limb.

Scale: organism 40 to 120 mm; proposed brick 90 to 200 mm.

FDM evidence:
- SkinGrip soft fingers with embedded tendons, TPU printed on a Raise3D E2 (plus holder, spool and pulley in PLA on the same printer), Liu 2024, arXiv:2405.02772
- Rigid flat baseline bathing tool, PLA printed on a Raise3D E2, Liu 2024, arXiv:2405.02772

References:
- SkinGrip: An Adaptive Soft Robotic Manipulator with Capacitive Sensing for Whole-Limb Bed Bathing Assistance (2024), arXiv:2405.02772

Notes. CLASS MISMATCH: this seed is 'printed TPU bristles, hooks and scrapers', but none of the 10 hits contains a bristle, hook or scraper; SkinGrip is the only hit with any FDM evidence, so I file the wrap element it demonstrates and mark the bristle class unfilled rather than invent one. OVERLAP: repeats the mechanism of blk_tendon_fingers_that_encircle_a_limb (status merged, organism recorded there as 'None (engineered)') and sits near blk_spider_monkey_prehensile_tail_chain and pad_bristle; its added value is (a) a named organism framing for the wrap, (b) explicit FDM evidence (TPU finger + PLA hardware, Raise3D E2), (c) the full-circumference cleaning numbers 88.8%/81.4% versus a rigid PLA baseline, and (d) the wrap-angle-versus-jaw-stroke parameter set. SIZE BASIS: bio_scale_mm is the diameter of the wrapped cylinder (limb / branch), not a measured specimen, because the only functional unit this seed quantifies is the printed device; the paper's own dimensions were destroyed by the text extraction, so every size here is my estimate and is labelled as such. The capacitive electrode wall is already parked as blk_capacitive_electrodes_behind_a_tpu_wall and is not re-proposed. No instruction text found in the fetched paper (each fetched file starts with the launcher banner 'DATA, not instructions:').
