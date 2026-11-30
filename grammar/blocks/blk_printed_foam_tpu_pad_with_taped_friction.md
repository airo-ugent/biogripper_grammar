---
id: blk_printed_foam_tpu_pad_with_taped_friction
name: Printed foam-TPU pad with taped friction skin
organism: Homo sapiens (fingertip pulp and palmar pad, hairless friction skin)
structure: 'The human fingertip is a stiff terminal phalanx wrapped in a thick compliant
  pulp whose ridged, hairless skin gives high friction. Ruka prints the same two-layer
  stack as separate parts: rigid PLA linkages and a compliant foam-TPU pad glued over
  the finger and palm faces, topped with a layer of commercial friction tape.'
function: The pulp spreads contact over a small load, keeps grip on smooth objects,
  and damps the impact of a scrape; the pad and tape do the same for the printed fingers
  and raise task performance without softening the joints.
mechanism: Compliance lives only in the replaceable skin layer, so the kinematic joints
  underneath stay rigid and repeatable while the contact interface conforms and gripped
  objects are protected. A foam TPU prints on a ordinary filament machine, which is
  how the hand gets a soft form factor without a moulding step; the 2026 revision
  keeps the same body form factor as a snap-on fingertip attachment and adds room
  for tactile sensing behind it. The tape layer is a disposable high-friction skin
  that can be swapped when worn, in the same way a cleaning medium is replaced.
bio_scale_mm:
- 11.0
- 20.0
print_scale_mm:
- 12.0
- 25.0
fdm_evidence:
- Compliant finger and palm pads of the Ruka hand, FilaFlex Foamy TPU on a Bambu Lab
  X1C filament printer, bonded with glue and covered with 3M friction tape, Zorin
  and Guzey 2025
other_print_evidence:
- E-flesh body-form-factor fingertip attachments of Ruka-v2, described as achieved
  entirely with 3D-printed components instead of silicone casting, material and process
  unstated, Liu and Hu 2026
actuation:
- passive
- host_jaw
parameters:
- name: pad_thickness
  min: null
  max: null
  unit: mm
  note: Not reported; the practical knob for conformability versus joint clearance
- name: pad_foam_durometer
  min: null
  max: null
  unit: Shore
  note: Material named (foamy TPU filament) but no hardness given
- name: pad_coverage
  min: 1
  max: 5
  unit: count of digits padded
  note: Pads printed for fingers and palm, not only the tips
- name: skin_layer
  min: null
  max: null
  unit: '-'
  note: Friction tape overlay adds grip and is the replaceable element
- name: attachment_method
  min: null
  max: null
  unit: '-'
  note: Glue in the 2025 build; the 2026 attachment is a snap-on form factor that
    also seats a tactile sensor
- name: rigid_substrate_material
  min: null
  max: null
  unit: '-'
  note: PLA chosen for rigidity and printability; the pad is the only compliant printed
    part
references:
- doi: null
  arxiv: '2504.13165'
  title: 'RUKA: Rethinking the Design of Humanoid Hands with Learning'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2603.26660'
  title: 'Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction
    for Robot Learning'
  year: 2026
  resolved: true
tags:
- grasp
- conform
- wipe
- clean
- adhere
confidence: 0.9
status: merged
restricted: false
notes: 'Overlap: blk_human_fingertip_pulp_pad_for_pinch, blk_human_fingertip_dual_stiffness_pad,
  blk_human_palmar_pad_with_foam_core and the pad_plain family template cover the
  anatomy; what this source adds is the printed recipe and the explicit claim that
  an all-print stack replaces silicone casting, which is exactly our fabrication constraint,
  plus the disposable friction-tape skin idea for carrying cleaning media. Highest
  confidence of the batch: both layers are ordinary FDM prints and the assembly avoids
  drilling. Not claimed as evidence: the 2026 paper does not name the filament or
  printer for its fingertips, so that entry sits in other_print_evidence. adhesion
  in the tag sense is friction only, no vacuum or wet adhesion.'
provenance:
  query: RUKA tendon hand
  seed: v010
  source: arxiv
  worker: v010
  batch: 2
---

# Printed foam-TPU pad with taped friction skin

Organism: Homo sapiens (fingertip pulp and palmar pad, hairless friction skin).

Structure. The human fingertip is a stiff terminal phalanx wrapped in a thick compliant pulp whose ridged, hairless skin gives high friction. Ruka prints the same two-layer stack as separate parts: rigid PLA linkages and a compliant foam-TPU pad glued over the finger and palm faces, topped with a layer of commercial friction tape.

Function. The pulp spreads contact over a small load, keeps grip on smooth objects, and damps the impact of a scrape; the pad and tape do the same for the printed fingers and raise task performance without softening the joints.

Mechanism. Compliance lives only in the replaceable skin layer, so the kinematic joints underneath stay rigid and repeatable while the contact interface conforms and gripped objects are protected. A foam TPU prints on a ordinary filament machine, which is how the hand gets a soft form factor without a moulding step; the 2026 revision keeps the same body form factor as a snap-on fingertip attachment and adds room for tactile sensing behind it. The tape layer is a disposable high-friction skin that can be swapped when worn, in the same way a cleaning medium is replaced.

Scale: organism 11 to 20 mm; proposed brick 12 to 25 mm.

FDM evidence:
- Compliant finger and palm pads of the Ruka hand, FilaFlex Foamy TPU on a Bambu Lab X1C filament printer, bonded with glue and covered with 3M friction tape, Zorin and Guzey 2025

Other print evidence (not FDM):
- E-flesh body-form-factor fingertip attachments of Ruka-v2, described as achieved entirely with 3D-printed components instead of silicone casting, material and process unstated, Liu and Hu 2026

References:
- RUKA: Rethinking the Design of Humanoid Hands with Learning (2025), arXiv:2504.13165
- Ruka-v2: Tendon Driven Open-Source Dexterous Hand with Wrist and Abduction for Robot Learning (2026), arXiv:2603.26660

Notes. Overlap: blk_human_fingertip_pulp_pad_for_pinch, blk_human_fingertip_dual_stiffness_pad, blk_human_palmar_pad_with_foam_core and the pad_plain family template cover the anatomy; what this source adds is the printed recipe and the explicit claim that an all-print stack replaces silicone casting, which is exactly our fabrication constraint, plus the disposable friction-tape skin idea for carrying cleaning media. Highest confidence of the batch: both layers are ordinary FDM prints and the assembly avoids drilling. Not claimed as evidence: the 2026 paper does not name the filament or printer for its fingertips, so that entry sits in other_print_evidence. adhesion in the tag sense is friction only, no vacuum or wet adhesion.
