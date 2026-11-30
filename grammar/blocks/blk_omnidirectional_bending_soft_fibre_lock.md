---
id: blk_omnidirectional_bending_soft_fibre_lock
name: Omnidirectional bending-soft fibre lock
organism: None reported (engineered fibre bundle selected over granular and layer
  jamming; the sources' own comparators are jammed feet, arms and fingers)
structure: 'The same potted hexagonal fibre bundle used as a link rather than as a
  tension member: fibres run along the link axis between two rigid caps, so the link
  is free to bend about either of the two axes normal to the fibres, and the sealed
  sleeve around it carries the clamp pressure. Reported lengths are 80 mm of fibre
  in a 120 mm unit at 1.5-3.0 mm fibre diameter.'
function: A wrist or finger segment that conforms to a curved or concave surface in
  any direction and then locks in the shape it took, which is the wrap-first-jam-second
  half of a variable-stiffness gripper. It matters for wiping into bowls, sinks and
  under rims, where the load direction is not known in advance.
mechanism: Unjammed, the fibres slide across each other, so bending stiffness stays
  low about both orthogonal axes at the same time; the 2023 authors choose fibre jamming
  over layer jamming for exactly this reason, since stacked layers are the least deformable
  jamming type and only tune bending in one plane, with out-of-plane motion adding
  unwanted stiffness or buckling. Granular jamming is worse still in torsion, where
  grains slip into unfavourable configurations and their non-uniform distribution
  makes the structural stiffness hard to quantify. Jamming then rigidifies the bundle
  by the same membrane constriction the tendon uses, but the useful load path here
  is bending and torsion rather than tension.
bio_scale_mm:
- 80.0
- 120.0
print_scale_mm:
- 50.0
- 100.0
fdm_evidence: []
other_print_evidence:
- Multi-material PolyJet fibre bundles potted in rigid caps, built for tensile rather
  than bending use (Stratasys Connex3 Objet500, Vero / Agilus30), Liow 2023 and Brett
  2021
actuation:
- vacuum
- tendon
- passive
parameters:
- name: free_bending_axes
  min: 2
  max: 2
  unit: count
  note: the two directions normal to the fibre axis, kept soft when unjammed - the
    whole reason fibre jamming was picked
- name: fibre_diameter
  min: 1.5
  max: 3.0
  unit: mm
  note: tested range in the tensile study; carried over unchanged for a bending link
- name: fibre_layers_hexagonal
  min: 3
  max: 5
  unit: count
  note: hexagonal packing for contact area, which is what sets the locked bending
    stiffness
- name: link_fibre_length
  min: 80
  max: 80
  unit: mm
  note: 2023 unit; the segment between caps
- name: vacuum_gauge
  min: 0
  max: 50
  unit: kPa
  note: clamp pressure; the sources never quote a bending stiffness at any pressure
- name: layer_jamming_alternative
  min: null
  max: null
  unit: null
  note: 'rejected for a multi-DOF joint: planar orientation dependence and out-of-plane
    buckling'
references:
- doi: null
  arxiv: '2308.01758'
  title: A Compliant Robotic Leg Based on Fibre Jamming
  year: 2023
  resolved: true
- doi: null
  arxiv: '2109.04681'
  title: 'Jammkle: Fibre jamming 3D printed multi-material tendons and their application
    in a robotic ankle'
  year: 2021
  resolved: true
tags:
- conform
- wrap
- stiffen
- lock
- reach
confidence: 0.45
status: verified
restricted: false
notes: 'Overlaps jamming_string / blk_beaded_string (a bead chain that locks in bending),
  blk_compliant_bead_jamming_hinge, and the layer-jamming fingers blk_cross_layer_jamming_finger_body,
  blk_layer_jammed_printed_lamina_finger and blk_rotational_layer_jamming_printed_finger;
  blk_tendon_driven_finger_with_jamming_sheath already does granular sheath locking
  on a finger. The genuinely new content is the selection argument recorded in the
  2023 introduction - fibre jamming is the only jamming type soft in bending about
  both axes and tunable in tension - plus real fibre-scale geometry. IMPORTANT DOUBT:
  both papers characterise the bundle in TENSION only; the low-bending-stiffness and
  rigidification claims are their design rationale and citations to others'' work
  ([35]-[37] in the 2023 paper), not their measurement, so a printed bending-lock
  version is untested and this is why confidence sits at 0.45 and why no stiffness
  number is offered in parameters. bio_scale_mm carries no organism size, only the
  source''s own 80 mm fibre / 120 mm unit lengths; print_scale_mm [50, 100] is a finger
  or wrist segment length for a cobot gripper, chosen so the link stays within one
  print bed dimension and the 1.5-3 mm fibres print without support. An FDM version
  is close to the library''s printed-lamina geometry with the laminae replaced by
  parallel rods, so it should be prototyped against the existing layer-jamming cards
  as a comparison.'
provenance:
  query: fibre jamming
  seed: j008
  source: arxiv
  worker: j008
  batch: 3
---

# Omnidirectional bending-soft fibre lock

Organism: None reported (engineered fibre bundle selected over granular and layer jamming; the sources' own comparators are jammed feet, arms and fingers).

Structure. The same potted hexagonal fibre bundle used as a link rather than as a tension member: fibres run along the link axis between two rigid caps, so the link is free to bend about either of the two axes normal to the fibres, and the sealed sleeve around it carries the clamp pressure. Reported lengths are 80 mm of fibre in a 120 mm unit at 1.5-3.0 mm fibre diameter.

Function. A wrist or finger segment that conforms to a curved or concave surface in any direction and then locks in the shape it took, which is the wrap-first-jam-second half of a variable-stiffness gripper. It matters for wiping into bowls, sinks and under rims, where the load direction is not known in advance.

Mechanism. Unjammed, the fibres slide across each other, so bending stiffness stays low about both orthogonal axes at the same time; the 2023 authors choose fibre jamming over layer jamming for exactly this reason, since stacked layers are the least deformable jamming type and only tune bending in one plane, with out-of-plane motion adding unwanted stiffness or buckling. Granular jamming is worse still in torsion, where grains slip into unfavourable configurations and their non-uniform distribution makes the structural stiffness hard to quantify. Jamming then rigidifies the bundle by the same membrane constriction the tendon uses, but the useful load path here is bending and torsion rather than tension.

Scale: organism 80 to 120 mm; proposed brick 50 to 100 mm.

Other print evidence (not FDM):
- Multi-material PolyJet fibre bundles potted in rigid caps, built for tensile rather than bending use (Stratasys Connex3 Objet500, Vero / Agilus30), Liow 2023 and Brett 2021

References:
- A Compliant Robotic Leg Based on Fibre Jamming (2023), arXiv:2308.01758
- Jammkle: Fibre jamming 3D printed multi-material tendons and their application in a robotic ankle (2021), arXiv:2109.04681

Notes. Overlaps jamming_string / blk_beaded_string (a bead chain that locks in bending), blk_compliant_bead_jamming_hinge, and the layer-jamming fingers blk_cross_layer_jamming_finger_body, blk_layer_jammed_printed_lamina_finger and blk_rotational_layer_jamming_printed_finger; blk_tendon_driven_finger_with_jamming_sheath already does granular sheath locking on a finger. The genuinely new content is the selection argument recorded in the 2023 introduction - fibre jamming is the only jamming type soft in bending about both axes and tunable in tension - plus real fibre-scale geometry. IMPORTANT DOUBT: both papers characterise the bundle in TENSION only; the low-bending-stiffness and rigidification claims are their design rationale and citations to others' work ([35]-[37] in the 2023 paper), not their measurement, so a printed bending-lock version is untested and this is why confidence sits at 0.45 and why no stiffness number is offered in parameters. bio_scale_mm carries no organism size, only the source's own 80 mm fibre / 120 mm unit lengths; print_scale_mm [50, 100] is a finger or wrist segment length for a cobot gripper, chosen so the link stays within one print bed dimension and the 1.5-3 mm fibres print without support. An FDM version is close to the library's printed-lamina geometry with the laminae replaced by parallel rods, so it should be prototyped against the existing layer-jamming cards as a comparison.
