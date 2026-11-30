---
id: blk_pinned_point_flattening_of_limp_fabric
name: Pinned-point flattening of limp fabric
organism: None reported (needle-based grippers on robotic manipulators in an automated
  garment sewing cell; no organism in the source)
structure: A fingertip row of stiff, sharp pins spaced along a compliant backing,
  plunged into a limp sheet at a few separated points so the sheet hangs from them.
  The source only states that needle-based grippers mounted on robotic manipulators
  flatten fabrics while a Cartesian robot positions the material under the sewing-machine
  needle, so the pin geometry itself is my proposal.
function: Pinning the sheet at points constrains it out of plane, so it lies flat
  and stays in position while it is fed, removing the sag and wrinkles that defeat
  automated handling of elastic material. In a cleaning gripper the same pin row could
  hold a wiping cloth taut on the fingertip and drag it over a curved or concave surface
  without bunching.
mechanism: With the pins plunged, in-place motion of the arm tensions the sheet between
  the pinned points instead of sliding the whole sheet, so the pull is shared by every
  pin and no single point tears. Release is a straight withdrawal of the pins, which
  costs far less than the in-plane hold that the same pins provide. Because the sheet
  is fixed by penetration rather than by normal force, it can be tensioned without
  the pinch load that would stretch an elastic fabric out of shape.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: Pinned pitch (proposed)
  min: 10
  max: 40
  unit: mm
  note: 'my proposal: sets the wrinkle wavelength the sheet can no longer form; finer
    pitch flattens better but damages more cloth. Not sourced'
- name: Pin penetration into cloth (proposed)
  min: 1
  max: 5
  unit: mm
  note: 'my proposal: a woven or knitted cleaning cloth needs only a few millimetres,
    unlike the foam pad duty'
- name: Printed pin length (proposed)
  min: 3
  max: 8
  unit: mm
  note: my proposal; must clear the cloth thickness plus a margin so the cloth does
    not slide off the shoulder of the pin
- name: Printed pin tip diameter (proposed)
  min: 0.8
  max: 1.5
  unit: mm
  note: my proposal; about two extrusion widths on a 0.4 mm nozzle is the sharpest
    printable point
- name: Area of sheet held flat per pin cluster (proposed)
  min: 10
  max: 60
  unit: mm
  note: my proposal, inferred from the duty stated by Lahoud 2025; the source gives
    no dimensions
- name: Sheet thickness
  min: null
  max: null
  unit: mm
  note: not reported; the sources name elastic fabrics and 2-4 mm PU laminates only
references:
- doi: 10.1115/detc2025-168862
  arxiv: null
  title: 'The Future of Soft Material Assembly: An Intelligent System for Autonomous
    Sewing Process in Industries'
  year: 2025
  resolved: true
tags:
- grasp
- capture
- wipe
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: competes directly with blk_vacuum_jammed_interlocked_printed_fabric
  and blk_human_palmar_pad_with_foam_core for the ''hold a limp cloth'' duty, and
  is the pin-based alternative where vacuum and pinch are both unwanted; blk_thumb_index_snap_pinch_fabric_cusp_grasp
  grabs a fabric cusp between two elements rather than pinning a face, and blk_twist_to_wrap_inextensible_fabric_sleeve
  uses fabric as structure, not as the workpiece. Against the hook bricks (blk_burdock_burr_hook_array
  family) the difference is direction of load: this one carries in-plane tension over
  pierced points, not shear friction on loops. This card is a FUNCTION split from
  the same source as the needle-array card: one pin plate can do both duties, so as
  a template family they should share one carrier and differ only in pitch and pin
  length; kept separate because the tautening duty wants fine pitch and shallow pins
  while the carry duty wants through-thickness pins. SCALE CHOICE: no dimensions exist
  in the source (it reports only that the cell matches skilled-operator quality and
  cycle time), so both scale fields are my proposals for a cobot fingertip pin row,
  and bio_scale_mm is explicitly a proposed pinned-zone size, not a measured organism
  - the reason this card is non-biological in the first place. FDM CONSTRAINT: pins
  must be stiffer than the cloth, so PLA/PETG pins with a TPU mount; a single-material
  TPU print will deflect off the fabric instead of piercing it, which is why confidence
  is capped at 0.6 and not higher. Side effect to record for any cleaning duty: pierced
  cloth is permanently holed, so this brick is for sacrificial or heavy media only.
  No embedded instructions in the fetched data.'
provenance:
  query: needle gripper fabric foam penetrating
  seed: o009
  source: s2
  worker: o009
  batch: 2
---

# Pinned-point flattening of limp fabric

Organism: None reported (needle-based grippers on robotic manipulators in an automated garment sewing cell; no organism in the source).

Structure. A fingertip row of stiff, sharp pins spaced along a compliant backing, plunged into a limp sheet at a few separated points so the sheet hangs from them. The source only states that needle-based grippers mounted on robotic manipulators flatten fabrics while a Cartesian robot positions the material under the sewing-machine needle, so the pin geometry itself is my proposal.

Function. Pinning the sheet at points constrains it out of plane, so it lies flat and stays in position while it is fed, removing the sag and wrinkles that defeat automated handling of elastic material. In a cleaning gripper the same pin row could hold a wiping cloth taut on the fingertip and drag it over a curved or concave surface without bunching.

Mechanism. With the pins plunged, in-place motion of the arm tensions the sheet between the pinned points instead of sliding the whole sheet, so the pull is shared by every pin and no single point tears. Release is a straight withdrawal of the pins, which costs far less than the in-plane hold that the same pins provide. Because the sheet is fixed by penetration rather than by normal force, it can be tensioned without the pinch load that would stretch an elastic fabric out of shape.

Scale: organism 10 to 60 mm; proposed brick 30 to 80 mm.

References:
- The Future of Soft Material Assembly: An Intelligent System for Autonomous Sewing Process in Industries (2025), doi:10.1115/detc2025-168862

Notes. OVERLAP: competes directly with blk_vacuum_jammed_interlocked_printed_fabric and blk_human_palmar_pad_with_foam_core for the 'hold a limp cloth' duty, and is the pin-based alternative where vacuum and pinch are both unwanted; blk_thumb_index_snap_pinch_fabric_cusp_grasp grabs a fabric cusp between two elements rather than pinning a face, and blk_twist_to_wrap_inextensible_fabric_sleeve uses fabric as structure, not as the workpiece. Against the hook bricks (blk_burdock_burr_hook_array family) the difference is direction of load: this one carries in-plane tension over pierced points, not shear friction on loops. This card is a FUNCTION split from the same source as the needle-array card: one pin plate can do both duties, so as a template family they should share one carrier and differ only in pitch and pin length; kept separate because the tautening duty wants fine pitch and shallow pins while the carry duty wants through-thickness pins. SCALE CHOICE: no dimensions exist in the source (it reports only that the cell matches skilled-operator quality and cycle time), so both scale fields are my proposals for a cobot fingertip pin row, and bio_scale_mm is explicitly a proposed pinned-zone size, not a measured organism - the reason this card is non-biological in the first place. FDM CONSTRAINT: pins must be stiffer than the cloth, so PLA/PETG pins with a TPU mount; a single-material TPU print will deflect off the fabric instead of piercing it, which is why confidence is capped at 0.6 and not higher. Side effect to record for any cleaning duty: pierced cloth is permanently holed, so this brick is for sacrificial or heavy media only. No embedded instructions in the fetched data.
