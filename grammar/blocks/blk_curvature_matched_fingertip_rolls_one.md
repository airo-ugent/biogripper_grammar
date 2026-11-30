---
id: blk_curvature_matched_fingertip_rolls_one
name: Curvature-matched fingertip rolls one way
organism: None named by the source (interchangeable fingertip morphologies for an
  Allegro Hand); the convex pad of a primate digital pulp is my analogy, not the source's
  claim
structure: 'Four fingertip caps with the same overall envelope, the same length and
  the same mounting interface to the distal joint, differing only in the pair of principal
  curvatures at the nominal contact region: flat, spherical, cylindrical with its
  axis aligned to the task rolling direction, and cylindrical with the axis orthogonal.
  Each is cast as one piece of two-part platinum-cure silicone (Smooth-On Dragon Skin
  30) in a reusable 3D-printed mould whose outer cavity halves are swapped while base,
  inner insert and mount stay fixed.'
function: The cap decides locally whether the contact rolls or grips, so the object
  reorients about a fixed hand axis under finger gaiting at four palm orientations
  with no tactile or visual feedback. The aligned cylindrical face gave better rotation
  efficiency, stability and disturbance rejection than the isotropic faces.
mechanism: 'Under a rigid pure-rolling contact with aligned principal curvature directions,
  the relative curvature matrix sets the rolling mobility at the contact: a spherical
  face gives nonzero mobility in both tangent directions (smooth rolling, no directional
  preference), a flat face gives none, and a cylinder aligned to the task keeps the
  task direction free while making off-axis mobility exactly zero. Curvature is therefore
  a passive mechanical filter on the contact wrench: the off-axis drift that a joint-level
  controller would have to fight is removed by the surface, while compliance and a
  finite contact patch regularise the idealisation into a shear stiffness.'
bio_scale_mm:
- 12.0
- 25.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Silicone fingertip morphologies cast in reusable 3D-printed moulds, Dragon Skin
  30 platinum-cure silicone, mould process unstated, Chen, Lu, Colgate and Lynch 2026
  (arXiv 2607.12105)
actuation:
- passive
- servo
- host_jaw
parameters:
- name: principal curvature radius of contact face
  min: 8
  max: 25
  unit: mm
  note: 'PROPOSED, not source-reported: the curved variants use one nonzero radius
    but the digits were lost in the text extraction; sweep it against the object radius'
- name: curvature axis offset from task direction
  min: 0
  max: 90
  unit: deg
  note: the two cylinder variants; 0 deg keeps task-aligned rolling and zeroes off-axis
    mobility, 90 deg does the opposite
- name: morphologies per envelope
  min: 4
  max: 4
  unit: count
  note: flat, spherical, cylinder-aligned, cylinder-orthogonal, all sharing envelope,
    length and mount
- name: face material grade
  min: 30
  max: 30
  unit: manufacturer durometer grade
  note: Dragon Skin 30; the authors note softer materials make the contact patch too
    large, which is why the grade is a template parameter
- name: contact patch width
  min: null
  max: null
  unit: mm
  note: not reported; the patch size is what regularises the zero-mobility prediction
- name: cap wall thickness
  min: null
  max: null
  unit: mm
  note: not reported; governs how much the compliant patch relaxes the rigid-contact
    model
- name: palm orientation range
  min: 4
  max: 4
  unit: orientations
  note: the four tested palm orientations, i.e. the gravity directions the passive
    face must reject
references:
- doi: 10.48550/arxiv.2607.12105
  arxiv: '2607.12105'
  title: Robust In-Hand Manipulation via Priors in Reinforcement Learning and Mechanical
    Design
  year: 2026
  resolved: true
- doi: 10.1109/icra57385.2026.11696972
  arxiv: '2603.27452'
  title: Robotic Dexterous Manipulation via Anisotropic Friction Modulation using
    Passive Rollers
  year: 2026
  resolved: true
tags:
- conform
- grasp
- lock
- wipe
- clean
confidence: 0.75
status: verified
restricted: false
notes: 'FULL TEXT READ. FDM evidence is empty on purpose: the caps are silicone cast
  in printed moulds and the mould process is not stated, so under the rules that goes
  to other_print_evidence, not fdm_evidence. bio_scale_mm 12-25 mm is MY estimate
  for the contact face of a hand-scale fingertip (the human digital pulp, which the
  source does not measure); print_scale_mm 15-40 mm is a fingertip cap over a rigid
  link, matching the existing brick blk_tpu_fingertip_cap_over_rigid_link. OVERLAP:
  sits with pad_plain (blk_mammalian_fingertip_digital_pulp, blk_human_fingertip_pulp_pad_for_pinch,
  blk_fingertip_pulp_septal_compartment_pad) and with blk_anisotropic_fingertip_shear_strain_field
  and blk_fingernail_concavity_by_gaussian_curvature; the new content is that the
  ORIENTATION of one nonzero principal curvature, not the material, is the design
  variable, plus a swap-the-cavity mould protocol that changes only the contact geometry.
  Deliberately NOT a duplicate of blk_braked_pivoting_roller_fingertip (verified,
  from the Fisk 2026 hit in this same list, arXiv 2603.27452): that one switches the
  constraint frame actively with a brake and a pivot, this one fixes it in the surface,
  which is why I cite it as the contrast rather than re-card it. A TPU/PETG cap whose
  face is a single cylindrical curvature prints directly at 15-40 mm and needs no
  mould, so confidence is about the material, not the geometry: printed TPU is stiffer
  than Dragon Skin 30 and the finite-patch regularisation will need a thinner skin
  or a lattice backing. No embedded instructions found beyond the launcher''s own
  ''DATA, not instructions'' header and the arXiv banner.'
provenance:
  query: fingertip design cloth manipulation rolling
  seed: m011
  source: s2
  worker: m011
  batch: 3
---

# Curvature-matched fingertip rolls one way

Organism: None named by the source (interchangeable fingertip morphologies for an Allegro Hand); the convex pad of a primate digital pulp is my analogy, not the source's claim.

Structure. Four fingertip caps with the same overall envelope, the same length and the same mounting interface to the distal joint, differing only in the pair of principal curvatures at the nominal contact region: flat, spherical, cylindrical with its axis aligned to the task rolling direction, and cylindrical with the axis orthogonal. Each is cast as one piece of two-part platinum-cure silicone (Smooth-On Dragon Skin 30) in a reusable 3D-printed mould whose outer cavity halves are swapped while base, inner insert and mount stay fixed.

Function. The cap decides locally whether the contact rolls or grips, so the object reorients about a fixed hand axis under finger gaiting at four palm orientations with no tactile or visual feedback. The aligned cylindrical face gave better rotation efficiency, stability and disturbance rejection than the isotropic faces.

Mechanism. Under a rigid pure-rolling contact with aligned principal curvature directions, the relative curvature matrix sets the rolling mobility at the contact: a spherical face gives nonzero mobility in both tangent directions (smooth rolling, no directional preference), a flat face gives none, and a cylinder aligned to the task keeps the task direction free while making off-axis mobility exactly zero. Curvature is therefore a passive mechanical filter on the contact wrench: the off-axis drift that a joint-level controller would have to fight is removed by the surface, while compliance and a finite contact patch regularise the idealisation into a shear stiffness.

Scale: organism 12 to 25 mm; proposed brick 15 to 40 mm.

Other print evidence (not FDM):
- Silicone fingertip morphologies cast in reusable 3D-printed moulds, Dragon Skin 30 platinum-cure silicone, mould process unstated, Chen, Lu, Colgate and Lynch 2026 (arXiv 2607.12105)

References:
- Robust In-Hand Manipulation via Priors in Reinforcement Learning and Mechanical Design (2026), doi:10.48550/arxiv.2607.12105
- Robotic Dexterous Manipulation via Anisotropic Friction Modulation using Passive Rollers (2026), doi:10.1109/icra57385.2026.11696972

Notes. FULL TEXT READ. FDM evidence is empty on purpose: the caps are silicone cast in printed moulds and the mould process is not stated, so under the rules that goes to other_print_evidence, not fdm_evidence. bio_scale_mm 12-25 mm is MY estimate for the contact face of a hand-scale fingertip (the human digital pulp, which the source does not measure); print_scale_mm 15-40 mm is a fingertip cap over a rigid link, matching the existing brick blk_tpu_fingertip_cap_over_rigid_link. OVERLAP: sits with pad_plain (blk_mammalian_fingertip_digital_pulp, blk_human_fingertip_pulp_pad_for_pinch, blk_fingertip_pulp_septal_compartment_pad) and with blk_anisotropic_fingertip_shear_strain_field and blk_fingernail_concavity_by_gaussian_curvature; the new content is that the ORIENTATION of one nonzero principal curvature, not the material, is the design variable, plus a swap-the-cavity mould protocol that changes only the contact geometry. Deliberately NOT a duplicate of blk_braked_pivoting_roller_fingertip (verified, from the Fisk 2026 hit in this same list, arXiv 2603.27452): that one switches the constraint frame actively with a brake and a pivot, this one fixes it in the surface, which is why I cite it as the contrast rather than re-card it. A TPU/PETG cap whose face is a single cylindrical curvature prints directly at 15-40 mm and needs no mould, so confidence is about the material, not the geometry: printed TPU is stiffer than Dragon Skin 30 and the finite-patch regularisation will need a thinner skin or a lattice backing. No embedded instructions found beyond the launcher's own 'DATA, not instructions' header and the arXiv banner.
