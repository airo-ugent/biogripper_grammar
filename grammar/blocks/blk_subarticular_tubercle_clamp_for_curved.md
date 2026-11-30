---
id: blk_subarticular_tubercle_clamp_for_curved
name: Subarticular tubercle clamp for curved surfaces
organism: Litoria caerulea and other Hylidae/Rhacophoridae (tree frogs); subarticular
  tubercles of the digits
structure: Rounded ventral bumps sitting proximal to the terminal toe pads on each
  digit, built from the same keratinised epidermis as the pads (nanopillars present)
  but smaller, with shallower surface cells and much less pronounced intercellular
  channels. They form a second contact row behind the adhesive pads along the toe.
function: They let frogs hold and climb narrow curved cylinders (twigs, rods) where
  a flat pad alone cannot conform; on a non-adhesive rough cylinder the frogs nearly
  double the compressive force between opposite legs, switching from adhesion-dominated
  to clamp-dominated holding.
mechanism: On curved surfaces the frogs recruit tubercles in addition to pads, raising
  total contact area; the tubercles carry larger shear stress than the pads because
  their smaller size, proximal position and shallow cells make them far less prone
  to buckling under the tangential load. Friction and normal force are then of similar
  magnitude, i.e. holding is a clamp held up by friction rather than by suction.
bio_scale_mm:
- 1.2
- 4.7
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- host_jaw
- passive
parameters:
- name: tubercle dome diameter
  min: 2.0
  max: 6.0
  unit: mm
  note: not numbered in Endlein 2017; scaled up from 'smaller than the toe pad' (pads
    1.2-4.7 mm, Langowski 2018) to the coarsest feature a TPU print holds cleanly
- name: tubercle dome height / diameter
  min: 0.15
  max: 0.4
  unit: ratio
  note: proposed; shallow dome so the asperity flattens rather than buckles, mirroring
    the 'shallow cells' of the biological tubercle
- name: gripped cylinder radius
  min: 2.0
  max: 20.0
  unit: mm
  note: twigs and rods; Endlein tested transparent cylinders of several diameters
    but the abstract gives no numbers
- name: shear stress on tubercle vs pad
  min: 1.0
  max: 1.5
  unit: ratio
  note: 'Endlein 2017: tubercles ''withstand larger shear stresses than pads''; magnitude
    not in the abstract, bracket is my placeholder'
- name: friction to normal force ratio when climbing a cylinder
  min: 0.8
  max: 1.2
  unit: '-'
  note: 'Endlein 2017: roughly similar magnitudes - design target for jaw preload
    on tubes'
- name: clamp-force increase on non-adhesive surface
  min: 1.7
  max: 2.2
  unit: ratio
  note: '''nearly doubled'' compressive force between opposite legs (Endlein 2017)'
- name: channel width in tubercle skin
  min: 0.0
  max: 1.0
  unit: mm
  note: 'channels ''less pronounced'' than on pads (Endlein 2017): printed tubercles
    can be nearly channel-free, which also stops them holding a fluid film'
references:
- doi: 10.1098/rspb.2016.2867
  arxiv: null
  title: The use of clamping grips and friction pads by tree frogs for climbing curved
    surfaces
  year: 2017
  resolved: true
- doi: 10.1186/s12983-018-0273-x
  arxiv: null
  title: 'Tree frog attachment: mechanisms, challenges, and perspectives'
  year: 2018
  resolved: true
tags:
- grasp
- conform
- wipe
- lock
confidence: 0.62
status: verified
restricted: false
notes: 'Gap-filler for this library: no existing brick uses subarticular tubercles
  (''Suspended-tubercle tensegrity wrist joint'' is a different, limb-anatomy card).
  It is the only mechanism in this seed that is explicitly about CURVED and concave
  surfaces, i.e. exactly the cleaning task, and it is the one card whose geometry
  (2-6 mm domes in TPU) is trivially printable, which is why it carries no FDM evidence
  but still the highest confidence of the set. Overlaps in spirit with pad_plain (blk_infill_graded_tpu_friction_face,
  blk_printed_foam_tpu_pad_with_taped_friction) but those are flat conforming pads,
  not a second asperity row behind the pad. bio_scale_mm is the toe-pad diameter range
  from Langowski 2018 (1.2-1.5 mm Philautus, 2.5-3.6 mm Litoria) used as a proxy because
  Endlein gives no tubercle dimensions; the true tubercle is smaller. Needs a print-and-shear
  test on rods (TPU domes vs flat pad) to earn promotion in this class.'
provenance:
  query: tree frog toe pad friction
  seed: g018
  source: openalex
  worker: g018
  batch: 3
---

# Subarticular tubercle clamp for curved surfaces

Organism: Litoria caerulea and other Hylidae/Rhacophoridae (tree frogs); subarticular tubercles of the digits.

Structure. Rounded ventral bumps sitting proximal to the terminal toe pads on each digit, built from the same keratinised epidermis as the pads (nanopillars present) but smaller, with shallower surface cells and much less pronounced intercellular channels. They form a second contact row behind the adhesive pads along the toe.

Function. They let frogs hold and climb narrow curved cylinders (twigs, rods) where a flat pad alone cannot conform; on a non-adhesive rough cylinder the frogs nearly double the compressive force between opposite legs, switching from adhesion-dominated to clamp-dominated holding.

Mechanism. On curved surfaces the frogs recruit tubercles in addition to pads, raising total contact area; the tubercles carry larger shear stress than the pads because their smaller size, proximal position and shallow cells make them far less prone to buckling under the tangential load. Friction and normal force are then of similar magnitude, i.e. holding is a clamp held up by friction rather than by suction.

Scale: organism 1.2 to 4.7 mm; proposed brick 15 to 45 mm.

References:
- The use of clamping grips and friction pads by tree frogs for climbing curved surfaces (2017), doi:10.1098/rspb.2016.2867
- Tree frog attachment: mechanisms, challenges, and perspectives (2018), doi:10.1186/s12983-018-0273-x

Notes. Gap-filler for this library: no existing brick uses subarticular tubercles ('Suspended-tubercle tensegrity wrist joint' is a different, limb-anatomy card). It is the only mechanism in this seed that is explicitly about CURVED and concave surfaces, i.e. exactly the cleaning task, and it is the one card whose geometry (2-6 mm domes in TPU) is trivially printable, which is why it carries no FDM evidence but still the highest confidence of the set. Overlaps in spirit with pad_plain (blk_infill_graded_tpu_friction_face, blk_printed_foam_tpu_pad_with_taped_friction) but those are flat conforming pads, not a second asperity row behind the pad. bio_scale_mm is the toe-pad diameter range from Langowski 2018 (1.2-1.5 mm Philautus, 2.5-3.6 mm Litoria) used as a proxy because Endlein gives no tubercle dimensions; the true tubercle is smaller. Needs a print-and-shear test on rods (TPU domes vs flat pad) to earn promotion in this class.
