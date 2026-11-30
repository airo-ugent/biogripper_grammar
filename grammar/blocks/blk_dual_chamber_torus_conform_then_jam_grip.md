---
id: blk_dual_chamber_torus_conform_then_jam_grip
name: Dual-chamber torus conform-then-jam grip
organism: None named in the abstract (granular jamming; the application context is
  fruit harvesting)
structure: A toroidal ('donut') shell holding a granular fill, divided into two independently
  sealed chambers - one fed positive pneumatic pressure to mould the shell, one evacuated
  to jam the grains.
function: Engulfs targets of varied size and shape and holds them in mid air, without
  needing the object to be pressed down onto a table or an anvil surface.
mechanism: The pneumatic chamber makes the compliant shell flow around the target
  and take up its shape; the vacuum chamber then evacuates air from the granular bed
  so the grains interlock around it, converting a conforming contact into a locked
  one. The paper reports markedly larger retention forces than pure pneumatic grasping
  on the same object set.
bio_scale_mm:
- 50.0
- 150.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- vacuum
parameters:
- name: sealed chambers
  min: 2
  max: 2
  unit: count
  note: one moulding chamber, one jamming chamber, controlled separately
- name: torus major diameter
  min: null
  max: null
  unit: mm
  note: not in the abstract
- name: grain diameter
  min: null
  max: null
  unit: mm
  note: not in the abstract; the jamming threshold is set by grain size versus shell
    thickness
- name: moulding pressure
  min: null
  max: null
  unit: kPa
  note: not in the abstract
- name: jamming vacuum
  min: null
  max: null
  unit: kPa
  note: not in the abstract
- name: retention force gain over pure pneumatics
  min: null
  max: null
  unit: N
  note: the abstract claims significantly larger retention, no number
references:
- doi: null
  arxiv: '2212.06485'
  title: 'The Jamming Donut: A Free-Space Gripper based on Granular Jamming'
  year: 2022
  resolved: true
tags:
- grasp
- conform
- lock
- capture
confidence: 0.65
status: verified
restricted: false
notes: 'Abstract only (no text_file). Why it matters for this class: holding a bundled
  cloth or a wet sponge usually needs an anvil; free-space engulfment means the pad
  can be gripped from above against a curved surface being wiped, which is the operating
  case of this gripper. Overlap: blk_conform_then_lock_dual_layer_jamming_palm, blk_pleated_skin_rigid_liner_jamming_palm,
  blk_particle_fibre_jamming_self_lock, blk_vacuum_jammed_interlocked_printed_fabric_palm,
  blk_jamming_string / blk_beaded_string, blk_cross_layer_jamming_finger_body. The
  increment is the closed torus with two separated chambers (inflate to conform, evacuate
  to lock) rather than a bag or a layer stack. Printable path I propose, not from
  the source: a TPU-printed torus with an internal annular channel, filled with printed
  beads through a neck, then sealed - hence the moderate confidence. No fabrication
  process is stated in what I read, so both evidence lists stay empty by rule; bio_scale_mm
  is a handled-object size estimate, not an organism measurement.'
provenance:
  query: deformable object gripper
  seed: m006
  source: arxiv
  worker: m006
  batch: 3
---

# Dual-chamber torus conform-then-jam grip

Organism: None named in the abstract (granular jamming; the application context is fruit harvesting).

Structure. A toroidal ('donut') shell holding a granular fill, divided into two independently sealed chambers - one fed positive pneumatic pressure to mould the shell, one evacuated to jam the grains.

Function. Engulfs targets of varied size and shape and holds them in mid air, without needing the object to be pressed down onto a table or an anvil surface.

Mechanism. The pneumatic chamber makes the compliant shell flow around the target and take up its shape; the vacuum chamber then evacuates air from the granular bed so the grains interlock around it, converting a conforming contact into a locked one. The paper reports markedly larger retention forces than pure pneumatic grasping on the same object set.

Scale: organism 50 to 150 mm; proposed brick 60 to 140 mm.

References:
- The Jamming Donut: A Free-Space Gripper based on Granular Jamming (2022), arXiv:2212.06485

Notes. Abstract only (no text_file). Why it matters for this class: holding a bundled cloth or a wet sponge usually needs an anvil; free-space engulfment means the pad can be gripped from above against a curved surface being wiped, which is the operating case of this gripper. Overlap: blk_conform_then_lock_dual_layer_jamming_palm, blk_pleated_skin_rigid_liner_jamming_palm, blk_particle_fibre_jamming_self_lock, blk_vacuum_jammed_interlocked_printed_fabric_palm, blk_jamming_string / blk_beaded_string, blk_cross_layer_jamming_finger_body. The increment is the closed torus with two separated chambers (inflate to conform, evacuate to lock) rather than a bag or a layer stack. Printable path I propose, not from the source: a TPU-printed torus with an internal annular channel, filled with printed beads through a neck, then sealed - hence the moderate confidence. No fabrication process is stated in what I read, so both evidence lists stay empty by rule; bio_scale_mm is a handled-object size estimate, not an organism measurement.
