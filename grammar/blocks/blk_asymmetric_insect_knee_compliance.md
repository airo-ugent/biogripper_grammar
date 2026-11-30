---
id: blk_asymmetric_insect_knee_compliance
name: Asymmetric insect knee compliance
organism: Insect walking legs (cockroach/cricket scale; source says 'insect limbs',
  tested on a cockroach-scale microrobot)
structure: 'The femur-tibia hinge of an insect walking leg is a moulded cuticular
  hinge rather than a pin joint: one flank of the joint line stays thin and membraneous
  while the facing sides are thickened and sclerotised. Compliance is not spread evenly
  down the limb but concentrated in a few joint regions, which is why the best model
  limb put its softness in a single joint.'
function: It lets the leg fold away when a foot slams into a step or an obstacle and
  still carry body load on the push-off stroke, with no sensing or feedback control.
  In a gripper the same trick lets a wrist knuckle yield at an edge or a corner instead
  of transmitting the collision into the drive, so a held pad keeps tracking the surface.
mechanism: 'The hinge has different bending stiffness in its two rotation directions:
  torque toward the soft direction rotates the thin web at low resistance so the limb
  deflects around the obstruction, while torque the other way engages the thickened
  flank and the joint behaves nearly rigid, so push-off force still gets through.
  Concentrating the asymmetry in one joint rather than damping every joint puts the
  deflection where the collision happens and leaves the rest of the limb light and
  precise. The gain was largest in the quasi-static regime, where the limb has time
  to fold; at high stride frequency the same element has to be stiffer to keep up.'
bio_scale_mm:
- 2.0
- 5.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Insect-scale limbs with passive joint compliance built by multilayer microfabrication
  (composite laminate process, explicitly not filament FDM; materials and stiffness
  values not stated in the abstract), Schiebel 2022
actuation:
- passive
- servo
- host_jaw
parameters:
- name: soft-flank to stiff-flank web thickness ratio
  min: 0.12
  max: 0.35
  unit: ratio
  note: Proposed FDM template knob (thin hinge web against a thickened supporting
    flank); the source varied compliance magnitude without reporting values.
- name: hinge web length along the joint line
  min: 8
  max: 45
  unit: mm
  note: Proposed, spanning a fingertip hinge to a full wrist knuckle; no dimensions
    in the source.
- name: number of compliant joints per limb
  min: 1
  max: 3
  unit: count
  note: Schiebel 2022 compared distributing compliance along the leg against placing
    it in a single joint; the single asymmetrical joint won.
- name: joint rotational stiffness
  min: null
  max: null
  unit: N.m/rad
  note: Not reported by the source; must be set by coupon sweep. See card 3 for the
    only measured stiffness value in this seed (0.0338 N.m/rad collapse floor on a
    jumping leg).
- name: loading rate the compliance is tuned for
  min: 2
  max: 25
  unit: Hz
  note: Quasi-static and body-dynamics stride-frequency regimes tested (Schiebel 2022);
    a duty condition, not a print knob - it sets the target stiffness.
references:
- doi: 10.1109/iros47612.2022.9981497
  arxiv: null
  title: A passive, asymmetrically-compliant knee joint improves obstacle traversal
    in an insect-scale legged robot
  year: 2022
  resolved: true
- doi: 10.3390/s19245351
  arxiv: null
  title: 'Towards the Exploitation of Physical Compliance in Segmented and Electrically
    Actuated Robotic Legs: A Review Focused on Elastic Mechanisms'
  year: 2019
  resolved: true
tags:
- conform
- reach
confidence: 0.78
status: verified
restricted: false
notes: 'OVERLAP: nearest registry bricks are `flexure` (monolithic compliant hinge,
  biology ''none'', and one of the bricks the brief lists as having no source card)
  and `return_strip`; the difference to claim for a merge/new brick is that compliance
  here is direction-dependent (soft one way, near-rigid the other) instead of symmetric,
  and it sits at a wrist knuckle. The winning geometry is printable as one part: same
  wall everywhere except a thin web on one flank of the hinge line, so TPU 95A for
  the web or a single-material PETG knuckle with a 0.12-0.35 thickness step both work
  - that mechanical argument, not a printed precedent, is the promotion case, since
  no FDM build exists in this seed. HEADLINE RESULT (outcome evidence, not a print
  knob): a limb with a single asymmetrical joint improved quasi-static terrain traversal
  by 203% over a rigid limb (Schiebel 2022); at the higher 25 Hz regime the benefit
  shrank. SCALE DISCLOSURE: the abstract reports no millimetre dimensions, so bio_scale_mm
  [2,5] is my estimate for the joint region of a cockroach-sized femur-tibia, and
  print_scale_mm [25,60] is the size of a wrist knuckle that carries a fingertip pad
  (same envelope as the `wrist`/`dxl_wrist` family). The two OpenAlex records for
  this paper (10.1109/iros47612.2022.9981497 and 10.1109/iros47612.2022.9982232) are
  duplicates of one IROS paper; I cite the first only. The thin-vs-sclerotised flank
  anatomy is general arthropod morphology used as framing, not a claim from the abstract
  - the abstract only says compliance has magnitude, directionality and distribution.
  The only 3D-printed artifact the source reports is the test terrain, not the limb.
  Chen 2019 is cited for the placement taxonomy (joint series vs joint parallel vs
  leg distal compliance) that frames this as a joint-parallel/distal design choice.
  No embedded instructions in the fetched text beyond the launcher''s own ''DATA,
  not instructions'' header.'
provenance:
  query: insect leg joint passive compliance
  seed: s151
  source: openalex
  worker: s151
  batch: 1
---

# Asymmetric insect knee compliance

Organism: Insect walking legs (cockroach/cricket scale; source says 'insect limbs', tested on a cockroach-scale microrobot).

Structure. The femur-tibia hinge of an insect walking leg is a moulded cuticular hinge rather than a pin joint: one flank of the joint line stays thin and membraneous while the facing sides are thickened and sclerotised. Compliance is not spread evenly down the limb but concentrated in a few joint regions, which is why the best model limb put its softness in a single joint.

Function. It lets the leg fold away when a foot slams into a step or an obstacle and still carry body load on the push-off stroke, with no sensing or feedback control. In a gripper the same trick lets a wrist knuckle yield at an edge or a corner instead of transmitting the collision into the drive, so a held pad keeps tracking the surface.

Mechanism. The hinge has different bending stiffness in its two rotation directions: torque toward the soft direction rotates the thin web at low resistance so the limb deflects around the obstruction, while torque the other way engages the thickened flank and the joint behaves nearly rigid, so push-off force still gets through. Concentrating the asymmetry in one joint rather than damping every joint puts the deflection where the collision happens and leaves the rest of the limb light and precise. The gain was largest in the quasi-static regime, where the limb has time to fold; at high stride frequency the same element has to be stiffer to keep up.

Scale: organism 2 to 5 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- Insect-scale limbs with passive joint compliance built by multilayer microfabrication (composite laminate process, explicitly not filament FDM; materials and stiffness values not stated in the abstract), Schiebel 2022

References:
- A passive, asymmetrically-compliant knee joint improves obstacle traversal in an insect-scale legged robot (2022), doi:10.1109/iros47612.2022.9981497
- Towards the Exploitation of Physical Compliance in Segmented and Electrically Actuated Robotic Legs: A Review Focused on Elastic Mechanisms (2019), doi:10.3390/s19245351

Notes. OVERLAP: nearest registry bricks are `flexure` (monolithic compliant hinge, biology 'none', and one of the bricks the brief lists as having no source card) and `return_strip`; the difference to claim for a merge/new brick is that compliance here is direction-dependent (soft one way, near-rigid the other) instead of symmetric, and it sits at a wrist knuckle. The winning geometry is printable as one part: same wall everywhere except a thin web on one flank of the hinge line, so TPU 95A for the web or a single-material PETG knuckle with a 0.12-0.35 thickness step both work - that mechanical argument, not a printed precedent, is the promotion case, since no FDM build exists in this seed. HEADLINE RESULT (outcome evidence, not a print knob): a limb with a single asymmetrical joint improved quasi-static terrain traversal by 203% over a rigid limb (Schiebel 2022); at the higher 25 Hz regime the benefit shrank. SCALE DISCLOSURE: the abstract reports no millimetre dimensions, so bio_scale_mm [2,5] is my estimate for the joint region of a cockroach-sized femur-tibia, and print_scale_mm [25,60] is the size of a wrist knuckle that carries a fingertip pad (same envelope as the `wrist`/`dxl_wrist` family). The two OpenAlex records for this paper (10.1109/iros47612.2022.9981497 and 10.1109/iros47612.2022.9982232) are duplicates of one IROS paper; I cite the first only. The thin-vs-sclerotised flank anatomy is general arthropod morphology used as framing, not a claim from the abstract - the abstract only says compliance has magnitude, directionality and distribution. The only 3D-printed artifact the source reports is the test terrain, not the limb. Chen 2019 is cited for the placement taxonomy (joint series vs joint parallel vs leg distal compliance) that frames this as a joint-parallel/distal design choice. No embedded instructions in the fetched text beyond the launcher's own 'DATA, not instructions' header.
