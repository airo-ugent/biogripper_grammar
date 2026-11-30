---
id: blk_printed_tpu_flat_band_tendon
name: Printed TPU flat-band tendon
organism: Mammalia digital flexor tendon (my loose analogue only); the source is engineered
  and surveys no organism
structure: A looped flat band 6 mm wide and 1.5 mm thick, printed in TPU, with short
  integral pins that snap into slots in the PLA links. It rides on curved seats moulded
  into the rigid parts rather than through metal routing pins.
function: It carries servo pull to both finger joints of an underactuated two-link
  finger while staying slack enough to route itself. On an unplanned collision it
  stretches instead of snapping, so the finger survives shocks that would cut a cord
  tendon.
mechanism: Being wide and blunt, the band does not cut into the PLA links, which is
  why the design drops tensioning, clamping and low-friction routing pins altogether.
  Its elastic stretch is a series spring that absorbs overload, and the same printed-elastic
  idea carries the hinge duty in 16 x 20 x 1.5 mm TPU flexures with a 15 mm moment
  arm.
bio_scale_mm:
- 1.5
- 6.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence:
- TPU tendons (6 mm wide x 1.5 mm thick), TPU flexure joints (16 x 20 x 1.5 mm) and
  TPU finger pads printed on a stock Prusa i3 MK3S from Amazon Basics TPU filament,
  with PLA rigid links, pulleys and base, Zhou & Spiers 2023
other_print_evidence:
- the Yale OpenHand Model T42 finger pads and flexures this replaces are cast urethane
  (not printed by these authors), with urethane casting onto printed pad adapters
  named as the upgrade route, Zhou & Spiers 2023
actuation:
- tendon
- servo
- passive
parameters:
- name: tendon band width
  min: 6.0
  max: 6.0
  unit: mm
  note: source value; wide bands keep contact pressure on the rigid link low
- name: tendon band thickness
  min: 1.0
  max: 2.0
  unit: mm
  note: source value 1.5 mm; thinner is more flexible but stretches more
- name: flexure hinge thickness
  min: 1.0
  max: 1.5
  unit: mm
  note: source value 1.5 mm, the wall that sets hinge compliance and its slow loss
    of return
- name: flexure hinge length x width
  min: 16.0
  max: 20.0
  unit: mm
  note: source gives 16 mm length and 20 mm width for the printed joint
- name: joint and pulley moment arm
  min: 15.0
  max: 15.0
  unit: mm
  note: matched arm at joint and servo pulley, so servo angle reads roughly as link
    angle
- name: push-fit pin protrusion
  min: 3.0
  max: 3.0
  unit: mm
  note: printed pins expand inside PLA slots and stand proud for plier removal
- name: finger link width
  min: 30.0
  max: 30.0
  unit: mm
  note: source value, the direction into the page
- name: finger base spacing
  min: 70.0
  max: 70.0
  unit: mm
  note: source widened this 18 mm over the T42 to stop the two tendons clashing
references:
- doi: null
  arxiv: '2305.17029'
  title: 'InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements
    and Minimal Assembly Time'
  year: 2023
  resolved: true
- doi: null
  arxiv: '2603.19124'
  title: 'Tendon-Actuated Robots with a Tapered, Flexible Polymer Backbone: Design,
    Fabrication, and Modeling'
  year: 2026
  resolved: true
tags:
- grasp
- wrap
confidence: 0.9
status: verified
restricted: false
notes: 'Overlaps the existing route brick (blk_spider_monkey_prehensile_tail_chain,
  blk_split_tendon_chiasma_with_shared_sheath) and blk_muscle_tendon_series_elastic_joint
  / blk_strain_stiffening_series_elastic_tendon; the new content is manufactural evidence,
  not biology: a printed-elastic drivetrain that needs no tensioning, no fasteners
  and no routing pins, surviving 86,575 full finger curls over about 55 hours until
  only the servo''s gears jammed, with the distal flexure slowly losing its return
  to straight. I deliberately wrote no tapered-backbone card: Hansen 2026 is already
  merged as blk_tapered_backbone_curling_to_log_spiral, and I cite it here solely
  as second FDM evidence for printed TPU tendon drivetrains. SoftSnap (arXiv 2410.19169)
  is the same printed-TPU modularity idea but drives it with string, so it stays out
  of the references. bio_scale_mm gives the band''s own cross-section extents and
  print_scale_mm the finger it drives, since the source reports no organism.'
provenance:
  query: TPU printed gripper
  seed: t001
  source: arxiv
  worker: t001
  batch: 2
---

# Printed TPU flat-band tendon

Organism: Mammalia digital flexor tendon (my loose analogue only); the source is engineered and surveys no organism.

Structure. A looped flat band 6 mm wide and 1.5 mm thick, printed in TPU, with short integral pins that snap into slots in the PLA links. It rides on curved seats moulded into the rigid parts rather than through metal routing pins.

Function. It carries servo pull to both finger joints of an underactuated two-link finger while staying slack enough to route itself. On an unplanned collision it stretches instead of snapping, so the finger survives shocks that would cut a cord tendon.

Mechanism. Being wide and blunt, the band does not cut into the PLA links, which is why the design drops tensioning, clamping and low-friction routing pins altogether. Its elastic stretch is a series spring that absorbs overload, and the same printed-elastic idea carries the hinge duty in 16 x 20 x 1.5 mm TPU flexures with a 15 mm moment arm.

Scale: organism 1.5 to 6 mm; proposed brick 30 to 80 mm.

FDM evidence:
- TPU tendons (6 mm wide x 1.5 mm thick), TPU flexure joints (16 x 20 x 1.5 mm) and TPU finger pads printed on a stock Prusa i3 MK3S from Amazon Basics TPU filament, with PLA rigid links, pulleys and base, Zhou & Spiers 2023

Other print evidence (not FDM):
- the Yale OpenHand Model T42 finger pads and flexures this replaces are cast urethane (not printed by these authors), with urethane casting onto printed pad adapters named as the upgrade route, Zhou & Spiers 2023

References:
- InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements and Minimal Assembly Time (2023), arXiv:2305.17029
- Tendon-Actuated Robots with a Tapered, Flexible Polymer Backbone: Design, Fabrication, and Modeling (2026), arXiv:2603.19124

Notes. Overlaps the existing route brick (blk_spider_monkey_prehensile_tail_chain, blk_split_tendon_chiasma_with_shared_sheath) and blk_muscle_tendon_series_elastic_joint / blk_strain_stiffening_series_elastic_tendon; the new content is manufactural evidence, not biology: a printed-elastic drivetrain that needs no tensioning, no fasteners and no routing pins, surviving 86,575 full finger curls over about 55 hours until only the servo's gears jammed, with the distal flexure slowly losing its return to straight. I deliberately wrote no tapered-backbone card: Hansen 2026 is already merged as blk_tapered_backbone_curling_to_log_spiral, and I cite it here solely as second FDM evidence for printed TPU tendon drivetrains. SoftSnap (arXiv 2410.19169) is the same printed-TPU modularity idea but drives it with string, so it stays out of the references. bio_scale_mm gives the band's own cross-section extents and print_scale_mm the finger it drives, since the source reports no organism.
