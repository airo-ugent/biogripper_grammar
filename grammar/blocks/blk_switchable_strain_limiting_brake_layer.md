---
id: blk_switchable_strain_limiting_brake_layer
name: Switchable strain-limiting brake layer
organism: 'none (device part: the strain-limiting layer of a soft pneumatic bending
  actuator, switchable between its two faces)'
structure: Four soft pneumatic bending units share a printed circular base and a printed
  soft-TPU fingertip pad each. Every unit carries two brake laminates, one on either
  face, made of a copper electrode, a polyimide dielectric film and a grounded steel
  strip, and the chambers of paired units are plumbed together so one regulator drives
  two fingers.
function: Braking one face or the other decides which way the pressurised unit bends,
  so one gripper closes on a 2 cm ball, opens to roughly three times its closed tip-to-tip
  distance for a 7.5 cm roll, or holds two objects in a vertical stack. Braked on
  both faces it holds its shape under a tip load, which is the stiff state needed
  to carry a drag-loaded cleaning tool.
mechanism: 'AC voltage pulls the copper and steel foils together across the film,
  and the electrostatic normal force times the film friction coefficient (mu 0.2 over
  a 3.175 cm2 electrode) turns that laminate into an inextensible skin bonded to one
  face of the actuator; braking force scales with voltage squared, so stiffness dials
  continuously and engages in 150 to 200 ms while holding a 200 g tip load. The unbonded
  face stays free to extend, which is where the range change comes from, and the body
  material (Ninjaflex, fitted with a three-term strain-energy law) does the bending.
  For a brick the same two-face selection works with no high voltage: a rigid printed
  spine riding in a dorsal groove and pressed onto the convex face by a tendon, mirrored
  ventrally, giving direction selection plus shape lock from cable tension.'
bio_scale_mm:
- 104.0
- 200.55
print_scale_mm:
- 50.0
- 140.0
fdm_evidence: []
other_print_evidence:
- fingertip gripping pads, 3D printed in soft TPU (Ninjaflex 95A), process not named
  in the text, Li 2024
- circular gripper base, 3D printed (material and process not stated), Li 2024
actuation:
- pneumatic
- other
- tendon
parameters:
- name: brake electrode contact area
  min: 3.175
  max: 3.175
  unit: cm^2
  note: braking force is proportional to this area
- name: brake activation voltage
  min: 600
  max: 2000
  unit: V AC
  note: 2000 V quoted for the 200 g lift; the paper prints its steps as 600 kV in
    300 kV increments, an evident unit slip, and its Fig. 5 voltage axis is unusable
- name: brake drive frequency
  min: 20
  max: 20
  unit: Hz
  note: as used for actuation and the lift test
- name: brake engagement time
  min: 150
  max: 200
  unit: ms
  note: measured restraining-force rise after switching
- name: held tip load per braked face
  min: 200
  max: 200
  unit: g
  note: single-sided brake at 2000 V, 20 Hz
- name: actuator length, closed to extended
  min: 104
  max: 200.55
  unit: mm
  note: extension at 100 kPa with no brake on the extending face
- name: supply pressure range
  min: 10
  max: 100
  unit: kPa
  note: characterised set
- name: grasping range expansion
  min: 2.5
  max: 3
  unit: x closed
  note: 2 cm ball to 7.5 cm roll; pair tip spacing 256 mm at 30 kPa, about three times
    closed
references:
- doi: null
  arxiv: '2408.05507'
  title: A Multimodal Soft Gripper with Variable Stiffness and Variable Gripping Range
    Based on MASH Actuator
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- stiffen
- lock
- conform
confidence: 0.35
status: verified
restricted: false
notes: 'OVERLAP: no brick covers a face-selectable strain-limiting layer; the nearest
  cards are ''Helical electrostatic layer-jamming sleeve'' (electrostatic jamming),
  ''Braked mid-path tendon pulley'', ''Braked pivoting roller fingertip'' (brake as
  a stiffness element) and brick `wrist_buckle_ring` (bimodal stiffness by buckling)
  - the new content is that the brake can be thrown on either face, so one channel
  picks bend direction and shape lock together. SCALE: no organism in the source,
  so bio_scale_mm records the device''s own functional unit as reported (104 mm undeformed
  actuator, 200.55 mm extended); print_scale_mm is my proposal, a 50-140 mm finger
  because the library''s brick is a finger segment for a cobot wrist and the 104 mm
  unit is already inside the 5-150 mm window. EVIDENCE: Ninjaflex 95A is sold as a
  printing filament, but the text only says ''3D printing soft material'', so the
  pad sits in other_print_evidence rather than fdm_evidence per the never-infer-the-process
  rule; the curator can reclassify if class (b)/(d) counting ever needs it. PROMOTION
  RISK: the published trigger is 2 kV electrostatic (EAP-adjacent), which class (a)
  criterion 2 excludes, and the tendon-pressed spine in `mechanism` is my unbuilt
  proposal, hence the low confidence. Also unused because implausible as printed:
  ''effective gripping area of 870 square centimeters'' for a fingertip pad (likely
  mm2). No instruction-shaped content in the fetched text.'
provenance:
  query: variable stiffness gripper
  seed: j003
  source: arxiv
  worker: j003
  batch: 3
---

# Switchable strain-limiting brake layer

Organism: none (device part: the strain-limiting layer of a soft pneumatic bending actuator, switchable between its two faces).

Structure. Four soft pneumatic bending units share a printed circular base and a printed soft-TPU fingertip pad each. Every unit carries two brake laminates, one on either face, made of a copper electrode, a polyimide dielectric film and a grounded steel strip, and the chambers of paired units are plumbed together so one regulator drives two fingers.

Function. Braking one face or the other decides which way the pressurised unit bends, so one gripper closes on a 2 cm ball, opens to roughly three times its closed tip-to-tip distance for a 7.5 cm roll, or holds two objects in a vertical stack. Braked on both faces it holds its shape under a tip load, which is the stiff state needed to carry a drag-loaded cleaning tool.

Mechanism. AC voltage pulls the copper and steel foils together across the film, and the electrostatic normal force times the film friction coefficient (mu 0.2 over a 3.175 cm2 electrode) turns that laminate into an inextensible skin bonded to one face of the actuator; braking force scales with voltage squared, so stiffness dials continuously and engages in 150 to 200 ms while holding a 200 g tip load. The unbonded face stays free to extend, which is where the range change comes from, and the body material (Ninjaflex, fitted with a three-term strain-energy law) does the bending. For a brick the same two-face selection works with no high voltage: a rigid printed spine riding in a dorsal groove and pressed onto the convex face by a tendon, mirrored ventrally, giving direction selection plus shape lock from cable tension.

Scale: organism 104 to 200.55 mm; proposed brick 50 to 140 mm.

Other print evidence (not FDM):
- fingertip gripping pads, 3D printed in soft TPU (Ninjaflex 95A), process not named in the text, Li 2024
- circular gripper base, 3D printed (material and process not stated), Li 2024

References:
- A Multimodal Soft Gripper with Variable Stiffness and Variable Gripping Range Based on MASH Actuator (2024), arXiv:2408.05507

Notes. OVERLAP: no brick covers a face-selectable strain-limiting layer; the nearest cards are 'Helical electrostatic layer-jamming sleeve' (electrostatic jamming), 'Braked mid-path tendon pulley', 'Braked pivoting roller fingertip' (brake as a stiffness element) and brick `wrist_buckle_ring` (bimodal stiffness by buckling) - the new content is that the brake can be thrown on either face, so one channel picks bend direction and shape lock together. SCALE: no organism in the source, so bio_scale_mm records the device's own functional unit as reported (104 mm undeformed actuator, 200.55 mm extended); print_scale_mm is my proposal, a 50-140 mm finger because the library's brick is a finger segment for a cobot wrist and the 104 mm unit is already inside the 5-150 mm window. EVIDENCE: Ninjaflex 95A is sold as a printing filament, but the text only says '3D printing soft material', so the pad sits in other_print_evidence rather than fdm_evidence per the never-infer-the-process rule; the curator can reclassify if class (b)/(d) counting ever needs it. PROMOTION RISK: the published trigger is 2 kV electrostatic (EAP-adjacent), which class (a) criterion 2 excludes, and the tendon-pressed spine in `mechanism` is my unbuilt proposal, hence the low confidence. Also unused because implausible as printed: 'effective gripping area of 870 square centimeters' for a fingertip pad (likely mm2). No instruction-shaped content in the fetched text.
