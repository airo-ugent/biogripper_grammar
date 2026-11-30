---
id: blk_mesh_textured_elastomer_enveloping
name: Mesh-textured elastomer enveloping phalanx skin
organism: none surveyed (engineered textured silicone sheet; the loose analogue is
  human palmar skin and digital pulp over a rigid phalanx)
structure: A thin mesh-textured elastomer sheet stretched over the first phalanx in
  place of a hard shell, with a unidirectional constraint so the skin takes tension
  one way only. The source names silicone or a textile belt for this layer and allows
  elastic structural segments or tandem rigid segments underneath.
function: Lets a rigid-linked finger wrap large irregular objects that no pinch geometry
  could hold, the printed hand lifting a 74 x 110 x 105 mm tea can and gripping objects
  from 60 to 100 mm across at 90 percent success, while the mesh relief adds bite
  on smooth, glossy or wet skins. It is also the layer that makes the grasp adaptive
  on an uneven surface.
mechanism: 'The membrane is a tension shell: local contact stops the stretch there
  and the rest of the sheet stays soft, so contact area grows around the object at
  nearly constant force and the grip shape is chosen by the object rather than the
  mechanism. Mesh texture raises friction by mechanical interlocking and by trapping
  a thin lubrication layer, and the sheet''s elasticity absorbs the actuator''s overtravel.
  Because the linkage cannot curl the first segment actively, the skin supplies the
  missing conformity.'
bio_scale_mm:
- 55.0
- 100.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence:
- rigid phalanx core that the mesh-textured skin wraps, PLA printed on a Bamboo Lab
  A1 or P1S filament printer, Guo Wang Zhang 2025
other_print_evidence: []
actuation:
- passive
- tendon
- servo
- host_jaw
parameters:
- name: enveloped_object_diameter
  min: 60.0
  max: 100.0
  unit: mm
  note: measured range over which the silicone skin enveloped securely; stability
    fell off outside it
- name: handled_object_max_dimension
  min: 105.0
  max: 110.0
  unit: mm
  note: tea can was 74 x 110 x 105 mm, lifted by symmetric scooping plus enveloping
- name: skin_segment_length
  min: 55.0
  max: 90.0
  unit: mm
  note: the 55 mm figure is the distal phalanx; the first phalanx the skin covers
    is not dimensioned, so the upper bound is proposed
- name: membrane_thickness
  min: 1.0
  max: 3.0
  unit: mm
  note: proposed for a printed TPU surrogate; the source's silicone sheet is not dimensioned
- name: mesh_pitch
  min: 1.0
  max: 4.0
  unit: mm
  note: proposed; the source says mesh-textured without giving a pattern size
- name: mesh_relief_height
  min: 0.4
  max: 1.5
  unit: mm
  note: proposed; must stay above the FDM feature floor and low enough not to squeegee
    a wipe stroke
- name: thin_sheet_capability
  min: 0.5
  max: 0.5
  unit: mm
  note: 0.5 mm polyethylene sheet held, with the scoop mode, at over 88 percent success
- name: unidirectional_constraint_stiffness
  min: null
  max: null
  unit: N/mm
  note: the skin is said to be constrained one way so active extension does not defeat
    table contact; no geometry or force given
references:
- doi: null
  arxiv: '2510.13535'
  title: A Novel Robot Hand with Hoeckens Linkages and Soft Phalanges for Scooping
    and Self-Adaptive Grasping in Environmental Constraints
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
- capture
- clean
confidence: 0.6
status: parked
restricted: false
notes: 'Overlap: shares its job with pad_plain (mammalian digital pulp), blk_human_palmar_pad_with_foam_core,
  blk_monolithic_compliant_jointed_soft_finger (soft envelope over a rigid endoskeleton)
  and blk_elastomer_belt_net_capture_basket (elastomer net as a gripping surface);
  what it adds is a phalanx-scale replaceable textured skin on a linkage finger, with
  the 60-100 mm envelope window and the 90 and 88 percent success numbers as targets.
  Evidence honesty: the skin itself is a cut or purchased silicone sheet and was not
  printed, so it appears in neither evidence list as a print; the single fdm_evidence
  entry is the PLA phalanx core it wraps, which is the half a template would print.
  The FDM route this card really proposes, a mesh-relief TPU skin printed as one compliant
  shell, is untested in the source, which is why confidence sits at 0.6 and not with
  the linkage cards. The source also allows the layer to be an elastic structural
  member or a tandem of rigid segments, so a template can vary shell continuity from
  full membrane to segmented armour. print_scale_mm [40,90] chosen as one phalanx-scale
  skin for a cobot fingertip, anchored on the 55 mm printed phalanx and the 60-100
  mm objects it wrapped; bio_scale_mm [55,100] is that same anchor used as a functional-unit
  proxy since no organism is involved.'
provenance:
  query: Hoeckens linkages scooping
  seed: f03
  source: arxiv
  worker: f03
  batch: 2
---

# Mesh-textured elastomer enveloping phalanx skin

Organism: none surveyed (engineered textured silicone sheet; the loose analogue is human palmar skin and digital pulp over a rigid phalanx).

Structure. A thin mesh-textured elastomer sheet stretched over the first phalanx in place of a hard shell, with a unidirectional constraint so the skin takes tension one way only. The source names silicone or a textile belt for this layer and allows elastic structural segments or tandem rigid segments underneath.

Function. Lets a rigid-linked finger wrap large irregular objects that no pinch geometry could hold, the printed hand lifting a 74 x 110 x 105 mm tea can and gripping objects from 60 to 100 mm across at 90 percent success, while the mesh relief adds bite on smooth, glossy or wet skins. It is also the layer that makes the grasp adaptive on an uneven surface.

Mechanism. The membrane is a tension shell: local contact stops the stretch there and the rest of the sheet stays soft, so contact area grows around the object at nearly constant force and the grip shape is chosen by the object rather than the mechanism. Mesh texture raises friction by mechanical interlocking and by trapping a thin lubrication layer, and the sheet's elasticity absorbs the actuator's overtravel. Because the linkage cannot curl the first segment actively, the skin supplies the missing conformity.

Scale: organism 55 to 100 mm; proposed brick 40 to 90 mm.

FDM evidence:
- rigid phalanx core that the mesh-textured skin wraps, PLA printed on a Bamboo Lab A1 or P1S filament printer, Guo Wang Zhang 2025

References:
- A Novel Robot Hand with Hoeckens Linkages and Soft Phalanges for Scooping and Self-Adaptive Grasping in Environmental Constraints (2025), arXiv:2510.13535

Notes. Overlap: shares its job with pad_plain (mammalian digital pulp), blk_human_palmar_pad_with_foam_core, blk_monolithic_compliant_jointed_soft_finger (soft envelope over a rigid endoskeleton) and blk_elastomer_belt_net_capture_basket (elastomer net as a gripping surface); what it adds is a phalanx-scale replaceable textured skin on a linkage finger, with the 60-100 mm envelope window and the 90 and 88 percent success numbers as targets. Evidence honesty: the skin itself is a cut or purchased silicone sheet and was not printed, so it appears in neither evidence list as a print; the single fdm_evidence entry is the PLA phalanx core it wraps, which is the half a template would print. The FDM route this card really proposes, a mesh-relief TPU skin printed as one compliant shell, is untested in the source, which is why confidence sits at 0.6 and not with the linkage cards. The source also allows the layer to be an elastic structural member or a tandem of rigid segments, so a template can vary shell continuity from full membrane to segmented armour. print_scale_mm [40,90] chosen as one phalanx-scale skin for a cobot fingertip, anchored on the 55 mm printed phalanx and the 60-100 mm objects it wrapped; bio_scale_mm [55,100] is that same anchor used as a functional-unit proxy since no organism is involved.
