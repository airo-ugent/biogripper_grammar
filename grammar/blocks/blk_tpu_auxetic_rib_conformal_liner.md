---
id: blk_tpu_auxetic_rib_conformal_liner
name: TPU auxetic rib conformal liner
organism: None named for the liner itself (mechanical metamaterial); the paper's own
  biological framing is octopus arms, elephant trunks and worms
structure: A palmar liner of re-entrant auxetic cells stiffened by compliant ribs,
  printed in the same pass as the inside wall of a pneumatic TPU finger, over a strain-limiting
  bottom layer and zig-zag chambers that stop neighbouring chamber walls touching
  when the finger bends.
function: It lets one finger wrap convex, concave and irregular objects without a
  high local pressure, so soft or thin-skinned things are held without marking and
  the finger does not twist out of plane.
mechanism: Under compression the cells widen instead of necking in, so the liner opens
  laterally and moulds itself to the object outline, multiplying the real contact
  area; the ribs carry the shear so the soft lattice cannot roll out from under the
  load. In FE contact simulations the contact area rose and the contact pressure fell
  by up to a factor of 8.5, and the same fingers in two-, three- and four-finger modules
  grasped objects the liner-less version failed on entirely.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence:
- FDM monolithic pneumatic TPU finger with integrated auxetic-plus-rib metamaterial
  liner, printed in one step with no supports on a FlashForge Inventor in NinjaFlex
  TPU at 0.1 mm layer height, 0.4 mm extrusion width, 100% infill, 4 perimeter shells,
  240 C nozzle and 32 C bed, Tawk 2022
other_print_evidence: []
actuation:
- pneumatic
- passive
parameters:
- name: layer height
  min: 0.09
  max: 0.1
  unit: mm
  note: first layer 0.09 mm, primary 0.1 mm, the settings optimised for airtight walls
- name: extrusion width
  min: 0.4
  max: 0.4
  unit: mm
  note: also the minimum rib and texture feature size
- name: first layer width
  min: 0.125
  max: 0.125
  unit: mm
  note: Tawk 2022 airtightness recipe
- name: perimeter shells
  min: 4
  max: 4
  unit: count
  note: with 10 solid layers top and bottom and 100% infill setting; airtightness
    comes from shell count more than infill
- name: print orientation
  min: 0
  max: 0
  unit: deg
  note: printed along the finger width so no support material is needed; encode as
    an orientation flag, not a size
- name: contact pressure reduction
  min: 1
  max: 8.5
  unit: x
  note: FE result for the liner against irregular, rounded and spherical objects
- name: auxetic re-entrant cell angle
  min: null
  max: null
  unit: deg
  note: carried only in the paper's Figure 2, which the fetched text does not transcribe
- name: rib thickness
  min: null
  max: null
  unit: mm
  note: same, Figure 2 only; start at two extrusion widths
references:
- doi: 10.3389/frobt.2021.799230
  arxiv: null
  title: A 3D Printed Modular Soft Gripper Integrated With Metamaterials for Conformal
    Grasping
  year: 2022
  resolved: true
tags:
- conform
- grasp
- wrap
- wipe
confidence: 0.85
status: merged
restricted: false
notes: 'Overlaps blk_auxetic_rib_conforming_contact_liner and ''Auxetic rib conformal
  contact skin'', which appear to come from this same paper, and sits in the pad_plain
  contact-area lineage. Its value is the printable recipe and the single-step constraint
  (liner, chambers and strain-limiting layer in one TPU print, no supports, no post-processing),
  which is exactly what a brick template needs, plus the 8.5x contact-pressure number.
  Friction framing: this is vacuum-free grip, the pneumatic side is positive pressure
  and the liner itself is passive, so it can be re-used as a slip-liner over a tendon-driven
  or host-jaw finger. Doubts: no organism is named for the mechanism, so the biology
  in this card is thin; finger and cell dimensions are in Figure 2 and absent from
  the fetched text, so both scale brackets are my inference (bio_scale_mm is filled
  with the liner cell-to-finger-width scale since there is no organism); and the performance
  claims are FE simulations plus grasping demonstrations, not measured grip forces.'
provenance:
  query: 3D printed textured surface friction gripper
  seed: g025
  source: openalex
  worker: g025
  batch: 3
---

# TPU auxetic rib conformal liner

Organism: None named for the liner itself (mechanical metamaterial); the paper's own biological framing is octopus arms, elephant trunks and worms.

Structure. A palmar liner of re-entrant auxetic cells stiffened by compliant ribs, printed in the same pass as the inside wall of a pneumatic TPU finger, over a strain-limiting bottom layer and zig-zag chambers that stop neighbouring chamber walls touching when the finger bends.

Function. It lets one finger wrap convex, concave and irregular objects without a high local pressure, so soft or thin-skinned things are held without marking and the finger does not twist out of plane.

Mechanism. Under compression the cells widen instead of necking in, so the liner opens laterally and moulds itself to the object outline, multiplying the real contact area; the ribs carry the shear so the soft lattice cannot roll out from under the load. In FE contact simulations the contact area rose and the contact pressure fell by up to a factor of 8.5, and the same fingers in two-, three- and four-finger modules grasped objects the liner-less version failed on entirely.

Scale: organism 10 to 60 mm; proposed brick 60 to 140 mm.

FDM evidence:
- FDM monolithic pneumatic TPU finger with integrated auxetic-plus-rib metamaterial liner, printed in one step with no supports on a FlashForge Inventor in NinjaFlex TPU at 0.1 mm layer height, 0.4 mm extrusion width, 100% infill, 4 perimeter shells, 240 C nozzle and 32 C bed, Tawk 2022

References:
- A 3D Printed Modular Soft Gripper Integrated With Metamaterials for Conformal Grasping (2022), doi:10.3389/frobt.2021.799230

Notes. Overlaps blk_auxetic_rib_conforming_contact_liner and 'Auxetic rib conformal contact skin', which appear to come from this same paper, and sits in the pad_plain contact-area lineage. Its value is the printable recipe and the single-step constraint (liner, chambers and strain-limiting layer in one TPU print, no supports, no post-processing), which is exactly what a brick template needs, plus the 8.5x contact-pressure number. Friction framing: this is vacuum-free grip, the pneumatic side is positive pressure and the liner itself is passive, so it can be re-used as a slip-liner over a tendon-driven or host-jaw finger. Doubts: no organism is named for the mechanism, so the biology in this card is thin; finger and cell dimensions are in Figure 2 and absent from the fetched text, so both scale brackets are my inference (bio_scale_mm is filled with the liner cell-to-finger-width scale since there is no organism); and the performance claims are FE simulations plus grasping demonstrations, not measured grip forces.
