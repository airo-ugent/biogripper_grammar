---
id: blk_thick_sole_skin_as_chamber_wall
name: Thick sole skin as chamber wall
organism: Homo sapiens (human plantar heel skin, septal mesh and plantar fascia)
structure: Sole skin is the thickest skin in the body, and the fibroelastic septae
  of the fat pad anchor into it as well as into the calcaneus and into one another
  in a honeycomb, so the skin is a load-bearing wall of every chamber rather than
  a cover. Deep to the fat the plantar fascia forms a second tensile sheet against
  the bone.
function: It lets the cushion take repeated loading of 1.1 times body weight in walking
  and up to twice body weight in distance running without the soft filler being sheared
  off the bone or extruded sideways, and it keeps the septal mesh pre-tensioned so
  the pad recovers its shape.
mechanism: Under compression the confined fat tries to bulge radially; the skin shell
  and the deep fascia take that bulge as hoop tension, which is what converts a soft
  filler into a load-bearing cushion. Failure begins at the anchors, since with age
  the septae rupture and fat is lost, the compressibility index climbs towards 1.0
  and the pad stops cushioning. For a printed pad the lesson is that the shell and
  its anchoring set the stiffness ceiling and the shear resistance at the contact
  face, while the fill only tunes compliance.
bio_scale_mm:
- 13.33
- 16.79
print_scale_mm:
- 5.0
- 12.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: confined pad thickness
  min: 13.33
  max: 16.79
  unit: mm
  note: ultrasound heel pad thickness, healthy controls vs poorly controlled diabetics
    (Udoh 2019); none of these hits gives a standalone skin thickness
- name: peak force resisted by the cushion
  min: 1.1
  max: 2
  unit: x body weight
  note: walking 110% up to 200% in running, and the honeycomb septal-skin structure
    allowing the skin to resist twice body weight (Barua 2019)
- name: compressibility index, healthy to degraded
  min: 0.57
  max: 1
  unit: ratio
  note: 0.57-0.61 in use; HPCI approaching 1.00 is read clinically as loss of elasticity
    after septal rupture
- name: printed shell wall thickness
  min: 0.8
  max: 2.4
  unit: mm
  note: proposed (2-6 perimeter lines of TPU, or a PETG carrier shell under a TPU
    fill); no source value
- name: shell anchored faces
  min: 2
  max: 2
  unit: count
  note: skin face and calcaneal face of the septal mesh, i.e. the shell must be tied
    at both ends, not just rimmed
references:
- doi: 10.22271/ortho.2019.v5.i4j.1734
  arxiv: null
  title: 'Clinico-radiological study of heel pain patients with special reference
    to heel pad thickness: A hospital based study'
  year: 2019
  resolved: true
- doi: 10.1177/8756479319856283
  arxiv: null
  title: Sonographic Assessment of Heel Pad Thickness in Patients With Poorly Controlled
    Diabetes
  year: 2019
  resolved: true
- doi: 10.3389/fphys.2026.1835845
  arxiv: null
  title: 'Ultrasound-based evaluation of plantar fascia and heel fat pad thickness
    in patients with type 2 diabetes: an observational cross-sectional study'
  year: 2026
  resolved: true
tags:
- adhere
- wipe
- conform
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps blk_lateral_confinement_ring_for_soft_pad (a rigid rim does the same
  job badly - here the constraint is a tensioned shell bonded to both faces of the
  chambers, so hoop stress rather than a stiff ring), blk_dermis_to_bone_tethered_piston_columns,
  blk_keratin_fibril_reinforced_pad_skin, blk_dual_stiffness_fingertip_contact_shell
  and blk_low_infill_core_under_a_thermal_shell. The Posada-Ordax 2026 reference is
  supporting only: it found excellent ultrasound reliability (ICC 0.86-0.99) and load-dependent
  differences in plantar fascia thickness with diabetes, but no significant difference
  in heel fat pad thickness, so it grounds the deep tensile sheet, not the fat. Best
  evidence for this card is a Padua thesis abstract in the same hit list (Fontanella
  2012, handle 11577/3425822) that modelled skin as a fibre-reinforced anisotropic
  hyperelastic layer and the fat as visco-hyperelastic, validated on in situ heel
  tests with and without skin; it carries no DOI or arXiv id, so the schema forbids
  citing it and I record it here instead. The ''adhere'' tag means friction/shear
  transfer at the contact face; no FDM evidence for it exists in this seed.'
provenance:
  query: heel pad adipose chambers
  seed: rz003
  source: openalex
  worker: rz003
  batch: 3
---

# Thick sole skin as chamber wall

Organism: Homo sapiens (human plantar heel skin, septal mesh and plantar fascia).

Structure. Sole skin is the thickest skin in the body, and the fibroelastic septae of the fat pad anchor into it as well as into the calcaneus and into one another in a honeycomb, so the skin is a load-bearing wall of every chamber rather than a cover. Deep to the fat the plantar fascia forms a second tensile sheet against the bone.

Function. It lets the cushion take repeated loading of 1.1 times body weight in walking and up to twice body weight in distance running without the soft filler being sheared off the bone or extruded sideways, and it keeps the septal mesh pre-tensioned so the pad recovers its shape.

Mechanism. Under compression the confined fat tries to bulge radially; the skin shell and the deep fascia take that bulge as hoop tension, which is what converts a soft filler into a load-bearing cushion. Failure begins at the anchors, since with age the septae rupture and fat is lost, the compressibility index climbs towards 1.0 and the pad stops cushioning. For a printed pad the lesson is that the shell and its anchoring set the stiffness ceiling and the shear resistance at the contact face, while the fill only tunes compliance.

Scale: organism 13.33 to 16.79 mm; proposed brick 5 to 12 mm.

References:
- Clinico-radiological study of heel pain patients with special reference to heel pad thickness: A hospital based study (2019), doi:10.22271/ortho.2019.v5.i4j.1734
- Sonographic Assessment of Heel Pad Thickness in Patients With Poorly Controlled Diabetes (2019), doi:10.1177/8756479319856283
- Ultrasound-based evaluation of plantar fascia and heel fat pad thickness in patients with type 2 diabetes: an observational cross-sectional study (2026), doi:10.3389/fphys.2026.1835845

Notes. Overlaps blk_lateral_confinement_ring_for_soft_pad (a rigid rim does the same job badly - here the constraint is a tensioned shell bonded to both faces of the chambers, so hoop stress rather than a stiff ring), blk_dermis_to_bone_tethered_piston_columns, blk_keratin_fibril_reinforced_pad_skin, blk_dual_stiffness_fingertip_contact_shell and blk_low_infill_core_under_a_thermal_shell. The Posada-Ordax 2026 reference is supporting only: it found excellent ultrasound reliability (ICC 0.86-0.99) and load-dependent differences in plantar fascia thickness with diabetes, but no significant difference in heel fat pad thickness, so it grounds the deep tensile sheet, not the fat. Best evidence for this card is a Padua thesis abstract in the same hit list (Fontanella 2012, handle 11577/3425822) that modelled skin as a fibre-reinforced anisotropic hyperelastic layer and the fat as visco-hyperelastic, validated on in situ heel tests with and without skin; it carries no DOI or arXiv id, so the schema forbids citing it and I record it here instead. The 'adhere' tag means friction/shear transfer at the contact face; no FDM evidence for it exists in this seed.
