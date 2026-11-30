---
id: blk_modulus_contrast_between_tarsal_pad
name: Modulus contrast between tarsal pad types
organism: Medauroidea extradentata (Vietnamese stick insect, Phasmatodea) - arolium
  and euplantulae measured on the same living tarsus
structure: 'One leg carries two smooth pads of clearly different material: a very
  compliant pretarsal arolium and a stiffer tarsal euplantula whose face bears the
  nubs. Both are thin cuticle over a fluid-filled interior, and both are viscoelastic
  - their measured properties move with indentation depth and with indentation velocity.'
function: 'Material alone separates the two jobs before geometry does: the soft pad
  wets the surface and resists pull-off, the stiff pad deforms less, makes less contact,
  and instead resists shear when it is pressed. In ageing insects the pads stiffen
  and scar, and both adhesion and friction decline, which shows the property split
  is a working tolerance, not a fixed design constant.'
mechanism: 'In vivo AFM gives the arolium a lower effective elastic modulus and a
  higher work of adhesion, and the euplantulae the opposite - higher modulus, lower
  work of adhesion - confirming the functional specialisation with a materials measurement
  rather than a force test. Chemistry pushes the same way: the arolium secretion is
  long-chain methyl-branched hydrocarbons (fluid, capillary-enhancing), while the
  euplantula secretion is shorter and less branched, i.e. more viscous, which improves
  frictional contact rather than sticking. A printed brick needs neither fluid nor
  a second material: a soft, high-conformance zone (95A TPU, or high infill) where
  adhesion is wanted and a stiff, low-conformance zone (low infill, or a PETG/PLA
  backing ring) where only load-dependent friction is wanted.'
bio_scale_mm:
- 0.15
- 0.6
print_scale_mm:
- 12.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: stiffness ordering of the two zones
  min: null
  max: null
  unit: qualitative
  note: adhesive zone SOFTER than friction zone (AFM effective modulus, 10.1002/admi.202500616);
    no numeric ratio published in the abstract read
- name: soft face thickness
  min: 1
  max: 5
  unit: mm
  note: design proposal; thin skin over a stiff core is what makes the modulus contrast
    real in one print
- name: infill grading
  min: 20
  max: 100
  unit: '%'
  note: single-extruder route to the stiff/soft split; overlaps blk_infill_graded_tpu_friction_face
- name: filament Shore A of soft zone
  min: 60
  max: 95
  unit: Shore A
  note: no source number; TPU sweep
- name: loading rate
  min: null
  max: null
  unit: mm/s
  note: MUST be reported with any pad measurement - both pad types are viscoelastic
    and their apparent modulus changed with velocity and depth
- name: indentation depth
  min: null
  max: null
  unit: um
  note: 'same warning: AFM values are depth-dependent, so a pad test must fix its
    press depth'
- name: surface film state
  min: null
  max: null
  unit: nominal
  note: dry / viscous-film / fluid-film - a third knob, from the secretion contrast
    (10.1007/s10886-026-01713-7); no printed evidence
references:
- doi: 10.1002/admi.202500616
  arxiv: null
  title: Comparative Analysis of Mechanical Properties of Arolium and Euplantulae
    in Medauroidea extradentata (Phasmatodea), Using In Vivo Atomic Force Microscopy,
    Supports Functional Specialization of both Types of Attachment Pads
  year: 2025
  resolved: true
- doi: 10.1007/s10886-026-01713-7
  arxiv: null
  title: Cuticular Hydrocarbon Composition of Adhesive Secretions from Functionally
    Different Attachment Pads of the Stick Insect Medauroidea extradentata (Phasmatodea)
  year: 2026
  resolved: true
- doi: 10.3762/bjnano.15.72
  arxiv: null
  title: The effect of age on the attachment ability of stick insects (Phasmatodea)
  year: 2024
  resolved: true
tags:
- stiffen
- conform
- adhere
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: heavy with existing pad_plain sources - blk_infill_graded_tpu_friction_face,
  blk_spring_lamella_tpu_fingertip_pad, blk_tpu_fingertip_cap_over_rigid_link, and
  the bricks ''Modulus-graded fingertip skin stack'' (bricks.json:2864), ''Human fingertip
  dual-stiffness pad'' (:2336), ''Gradient-stiffness frog-pad micropillars'' (:2144).
  WHAT THIS CARD ADDS: (a) a measured, same-animal modulus and work-of-adhesion ordering
  that says WHICH zone to make soft, which the mammal-derived bricks do not settle;
  (b) the viscoelasticity warning - any pad benchmark that does not fix loading rate
  and press depth is not comparable; (c) a durability limit from 10.3762/bjnano.15.72
  (pad deflation, cuticle scarring, autofluorescence change consistent with stiffening
  after the final moult, with both adhesion and friction falling) - a TPU pad face
  is a consumable and the brick should be a replaceable skin; (d) surface-fluid chemistry
  as a separate control axis. DOUBT: all three sources are measurements on animals,
  none printed or modelled a polymer pad, so the FDM route rests on infill/durometer
  grading being printable (established elsewhere in the library) rather than on any
  evidence in this seed; the AFM abstract gives no numeric moduli, so most parameters
  are null.'
provenance:
  query: stick insect euplantulae friction
  seed: b002
  source: openalex
  worker: b002
  batch: 3
---

# Modulus contrast between tarsal pad types

Organism: Medauroidea extradentata (Vietnamese stick insect, Phasmatodea) - arolium and euplantulae measured on the same living tarsus.

Structure. One leg carries two smooth pads of clearly different material: a very compliant pretarsal arolium and a stiffer tarsal euplantula whose face bears the nubs. Both are thin cuticle over a fluid-filled interior, and both are viscoelastic - their measured properties move with indentation depth and with indentation velocity.

Function. Material alone separates the two jobs before geometry does: the soft pad wets the surface and resists pull-off, the stiff pad deforms less, makes less contact, and instead resists shear when it is pressed. In ageing insects the pads stiffen and scar, and both adhesion and friction decline, which shows the property split is a working tolerance, not a fixed design constant.

Mechanism. In vivo AFM gives the arolium a lower effective elastic modulus and a higher work of adhesion, and the euplantulae the opposite - higher modulus, lower work of adhesion - confirming the functional specialisation with a materials measurement rather than a force test. Chemistry pushes the same way: the arolium secretion is long-chain methyl-branched hydrocarbons (fluid, capillary-enhancing), while the euplantula secretion is shorter and less branched, i.e. more viscous, which improves frictional contact rather than sticking. A printed brick needs neither fluid nor a second material: a soft, high-conformance zone (95A TPU, or high infill) where adhesion is wanted and a stiff, low-conformance zone (low infill, or a PETG/PLA backing ring) where only load-dependent friction is wanted.

Scale: organism 0.15 to 0.6 mm; proposed brick 12 to 40 mm.

References:
- Comparative Analysis of Mechanical Properties of Arolium and Euplantulae in Medauroidea extradentata (Phasmatodea), Using In Vivo Atomic Force Microscopy, Supports Functional Specialization of both Types of Attachment Pads (2025), doi:10.1002/admi.202500616
- Cuticular Hydrocarbon Composition of Adhesive Secretions from Functionally Different Attachment Pads of the Stick Insect Medauroidea extradentata (Phasmatodea) (2026), doi:10.1007/s10886-026-01713-7
- The effect of age on the attachment ability of stick insects (Phasmatodea) (2024), doi:10.3762/bjnano.15.72

Notes. OVERLAP: heavy with existing pad_plain sources - blk_infill_graded_tpu_friction_face, blk_spring_lamella_tpu_fingertip_pad, blk_tpu_fingertip_cap_over_rigid_link, and the bricks 'Modulus-graded fingertip skin stack' (bricks.json:2864), 'Human fingertip dual-stiffness pad' (:2336), 'Gradient-stiffness frog-pad micropillars' (:2144). WHAT THIS CARD ADDS: (a) a measured, same-animal modulus and work-of-adhesion ordering that says WHICH zone to make soft, which the mammal-derived bricks do not settle; (b) the viscoelasticity warning - any pad benchmark that does not fix loading rate and press depth is not comparable; (c) a durability limit from 10.3762/bjnano.15.72 (pad deflation, cuticle scarring, autofluorescence change consistent with stiffening after the final moult, with both adhesion and friction falling) - a TPU pad face is a consumable and the brick should be a replaceable skin; (d) surface-fluid chemistry as a separate control axis. DOUBT: all three sources are measurements on animals, none printed or modelled a polymer pad, so the FDM route rests on infill/durometer grading being printable (established elsewhere in the library) rather than on any evidence in this seed; the AFM abstract gives no numeric moduli, so most parameters are null.
