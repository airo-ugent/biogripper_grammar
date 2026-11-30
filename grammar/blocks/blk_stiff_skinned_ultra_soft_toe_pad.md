---
id: blk_stiff_skinned_ultra_soft_toe_pad
name: Stiff-skinned ultra-soft toe pad
organism: Litoria caerulea (White's tree frog) toe pad, whole pad depth
structure: 'A two-layer sandwich: a 10-15 um keratinised epidermal surface layer that
  is silicone-rubber stiff, over a very soft hydrostatic interior (dermis with a dense
  capillary network and deformable lymph space), stiffest outside and softening with
  depth.'
function: Conforms to the substrate so a large real contact area is made at tiny loads,
  while the tough thin skin resists abrasion and the interior absorbs shock and stores
  the energy of landing; the gradient also lets juveniles and adults, immature and
  mature pads, differ in adhesion.
mechanism: Effective elastic modulus of the whole pad is 4-25 kPa - among the softest
  structures measured - yet the outer keratinised layer alone is 5-15 MPa, a modulus
  ratio near a thousand achieved with a step of only tens of micrometres. The stiffness
  gradient is produced by the dense sub-epidermal capillary network, so the pad is
  soft in compression (conforming) and tough at the contact (wear and crack resistance).
bio_scale_mm:
- 2.5
- 3.6
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: core effective elastic modulus
  min: 0.004
  max: 0.025
  unit: GPa
  note: 4-25 kPa whole-pad value from micro-indentation (Barnes 2011); a printed TPU
    lattice/infill should be tuned into this band
- name: skin elastic modulus
  min: 0.005
  max: 0.015
  unit: GPa
  note: 5-15 MPa outer keratinised layer (Scholz 2009, quoted in Barnes 2011); ~Shore
    A 30-60, i.e. a harder filament or a firmer infill zone
- name: skin thickness
  min: 0.01
  max: 0.015
  unit: mm
  note: biological value 10-15 um (Barnes 2011); a print cannot go below ~0.2-0.4
    mm, so the printed pad must be scaled as skin:core ratio, not absolute
- name: core thickness
  min: 1.0
  max: 6.0
  unit: mm
  note: 'proposed: enough soft depth to reach 4-25 kPa effective stiffness over a
    15-40 mm fingertip brick'
- name: modulus ratio skin to core
  min: 200
  max: 3750
  note: 5-15 MPa over 4-25 kPa; with printed materials realistically 2-20x, so the
    mechanism is only partially reproduced
  unit: '-'
- name: pad surface curvature radius (unloaded)
  min: 0.72
  max: 5.81
  unit: mm
  note: juveniles to adults of L. caerulea (Langowski 2018); a convex unloaded face
    needs less alignment energy and protects the contact from misalignment
references:
- doi: 10.1007/s00359-011-0658-1
  arxiv: null
  title: Elastic modulus of tree frog adhesive toe pads
  year: 2011
  resolved: true
- doi: 10.1186/s12983-018-0273-x
  arxiv: null
  title: 'Tree frog attachment: mechanisms, challenges, and perspectives'
  year: 2018
  resolved: true
tags:
- conform
- adhere
- wipe
- grasp
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps with blk_gradient_stiffness_frog_pad_micropillars (a PDMS/CaCO3 pillar
  gradient) and with the pad_plain stiffness-graded entries (blk_infill_graded_tpu_friction_face,
  blk_lateral_confinement_ring_for_soft_pad, blk_spring_array_tpu_fingertip_pad).
  Distinct contribution: the gradient is a THIN SKIN over a BULK soft body (wear face
  plus conformability), not a gradient along pillar height, and it gives the absolute
  modulus targets (4-25 kPa core / 5-15 MPa skin) a template can be validated against
  - these are the only pad moduli in this seed. Printable as a multi-material or two-infill
  pad: hard PETG/high-durometer skin over low-infill TPU. No source printed it; the
  closest is PDMS/CaCO3 replica work cited in the library, which is moulding, so both
  evidence lists stay empty.'
provenance:
  query: tree frog toe pad friction
  seed: g018
  source: openalex
  worker: g018
  batch: 3
---

# Stiff-skinned ultra-soft toe pad

Organism: Litoria caerulea (White's tree frog) toe pad, whole pad depth.

Structure. A two-layer sandwich: a 10-15 um keratinised epidermal surface layer that is silicone-rubber stiff, over a very soft hydrostatic interior (dermis with a dense capillary network and deformable lymph space), stiffest outside and softening with depth.

Function. Conforms to the substrate so a large real contact area is made at tiny loads, while the tough thin skin resists abrasion and the interior absorbs shock and stores the energy of landing; the gradient also lets juveniles and adults, immature and mature pads, differ in adhesion.

Mechanism. Effective elastic modulus of the whole pad is 4-25 kPa - among the softest structures measured - yet the outer keratinised layer alone is 5-15 MPa, a modulus ratio near a thousand achieved with a step of only tens of micrometres. The stiffness gradient is produced by the dense sub-epidermal capillary network, so the pad is soft in compression (conforming) and tough at the contact (wear and crack resistance).

Scale: organism 2.5 to 3.6 mm; proposed brick 15 to 40 mm.

References:
- Elastic modulus of tree frog adhesive toe pads (2011), doi:10.1007/s00359-011-0658-1
- Tree frog attachment: mechanisms, challenges, and perspectives (2018), doi:10.1186/s12983-018-0273-x

Notes. Overlaps with blk_gradient_stiffness_frog_pad_micropillars (a PDMS/CaCO3 pillar gradient) and with the pad_plain stiffness-graded entries (blk_infill_graded_tpu_friction_face, blk_lateral_confinement_ring_for_soft_pad, blk_spring_array_tpu_fingertip_pad). Distinct contribution: the gradient is a THIN SKIN over a BULK soft body (wear face plus conformability), not a gradient along pillar height, and it gives the absolute modulus targets (4-25 kPa core / 5-15 MPa skin) a template can be validated against - these are the only pad moduli in this seed. Printable as a multi-material or two-infill pad: hard PETG/high-durometer skin over low-infill TPU. No source printed it; the closest is PDMS/CaCO3 replica work cited in the library, which is moulding, so both evidence lists stay empty.
