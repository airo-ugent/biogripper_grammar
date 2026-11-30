---
id: blk_dorsoventrally_flattened_wedge_trunk_tip
name: Dorsoventrally flattened wedge trunk tip
organism: Loxodonta africana (African elephant) trunk
structure: 'The trunk tip is not circular: it is slightly flattened on the ventral
  side, and ELEANOR reproduces that with a 90 x 65 mm distal section against a 255
  x 235 mm proximal one, the two ends joined by a quadratic (parabolic) loft whose
  minimum sits at the tip.'
function: A flattened tip presents a thin leading edge that can be slipped into a
  gap or a crevice and still curl once it is inside, and the elephant uses the tip
  region to probe and grasp in tight places while lifting and handling objects up
  to tens of kilograms with the same organ.
mechanism: Second moment of area goes as the cube of the section dimension in each
  plane, so an ellipse 1.4 times wider than tall bends much more easily in the shallow
  plane than the deep one - an anisotropic bend axis with no extra part and no asymmetric
  material. Holding the minor axis ventral biases the arm's fold toward the direction
  it should close when it is inserted into a gap. A quadratic rather than linear taper
  keeps the arm comparatively stiff over most of its length and releases compliance
  only near the tip, so the wedge stays drivable instead of going floppy.
bio_scale_mm:
- 130.0
- 180.0
print_scale_mm:
- 20.0
- 120.0
fdm_evidence: []
other_print_evidence:
- tapered continuum body with elliptical sections flattened on the ventral side at
  the tip (90 x 65 mm distal, 255 x 235 mm proximal), Elastic DL160A resin (vat photopolymerisation),
  Naselli et al. 2026 (arXiv 2607.07622)
actuation:
- tendon
- passive
parameters:
- name: proximal section (major x minor)
  min: 235
  max: 255
  unit: mm
  note: left-to-right 255 mm, dorsoventral 235 mm, so the base is only mildly flattened
- name: distal section (major x minor)
  min: 65
  max: 90
  unit: mm
  note: left-to-right 90 mm, dorsoventral 65 mm, flattened on the ventral side as
    observed in the biological trunk
- name: distal axis ratio
  min: 1.38
  max: 1.38
  unit: ratio
  note: 90/65; the stiffness ratio between the two bend planes is this ratio cubed,
    about 2.6
- name: taper profile exponent
  min: 2
  max: 2
  unit: '-'
  note: quadratic loft (parabolic) with its minimum at the tip, not a linear cone
    as in Hansen 2026
- name: total length
  min: 850
  max: 850
  unit: mm
  note: source arm; scale down for a gripper brick keeping the two section ratios
- name: end plate thickness
  min: 8
  max: 8
  unit: mm
  note: monolithic with the lattice at both ends; the distal plate is the tendon anchor
- name: biological trunk length
  min: 1700
  max: 1700
  unit: mm
  note: derived from the source's stated ~0.5 rescaling of the measured Loxodonta
    trunk
references:
- doi: null
  arxiv: '2607.07622'
  title: 'Continuous and large-scale: ELEANOR, the soft architected arm inspired by
    the elephant trunk'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2603.19124'
  title: 'Tendon-Actuated Robots with a Tapered, Flexible Polymer Backbone: Design,
    Fabrication, and Modeling'
  year: 2026
  resolved: true
tags:
- reach
- scrape
- conform
confidence: 0.85
status: verified
restricted: false
notes: 'Overlap: sits beside blk_elephant_trunk_tip_projections and blk_crevice_wedging_tapered_probe_tip;
  the new content is the section anisotropy (elliptical, minor axis ventral) plus
  the quadratic loft law, neither of which the existing taper bricks state. Pure geometry,
  so I rate FDM reproduction high - an elliptical hollow tapered tube in TPU or PETG
  is a routine print - but no source prints this section in filament. Caveat: the
  functional benefit of the flattening (insertion into a gap, preferred fold plane)
  is my mechanical reading of the reported section, not a measured behaviour; the
  paper only says the shape mirrors the animal''s, and its demonstrated behaviour
  is whole-body wrapping.'
provenance:
  query: tapered continuum robot
  seed: c003
  source: arxiv
  worker: c003
  batch: 2
---

# Dorsoventrally flattened wedge trunk tip

Organism: Loxodonta africana (African elephant) trunk.

Structure. The trunk tip is not circular: it is slightly flattened on the ventral side, and ELEANOR reproduces that with a 90 x 65 mm distal section against a 255 x 235 mm proximal one, the two ends joined by a quadratic (parabolic) loft whose minimum sits at the tip.

Function. A flattened tip presents a thin leading edge that can be slipped into a gap or a crevice and still curl once it is inside, and the elephant uses the tip region to probe and grasp in tight places while lifting and handling objects up to tens of kilograms with the same organ.

Mechanism. Second moment of area goes as the cube of the section dimension in each plane, so an ellipse 1.4 times wider than tall bends much more easily in the shallow plane than the deep one - an anisotropic bend axis with no extra part and no asymmetric material. Holding the minor axis ventral biases the arm's fold toward the direction it should close when it is inserted into a gap. A quadratic rather than linear taper keeps the arm comparatively stiff over most of its length and releases compliance only near the tip, so the wedge stays drivable instead of going floppy.

Scale: organism 130 to 180 mm; proposed brick 20 to 120 mm.

Other print evidence (not FDM):
- tapered continuum body with elliptical sections flattened on the ventral side at the tip (90 x 65 mm distal, 255 x 235 mm proximal), Elastic DL160A resin (vat photopolymerisation), Naselli et al. 2026 (arXiv 2607.07622)

References:
- Continuous and large-scale: ELEANOR, the soft architected arm inspired by the elephant trunk (2026), arXiv:2607.07622
- Tendon-Actuated Robots with a Tapered, Flexible Polymer Backbone: Design, Fabrication, and Modeling (2026), arXiv:2603.19124

Notes. Overlap: sits beside blk_elephant_trunk_tip_projections and blk_crevice_wedging_tapered_probe_tip; the new content is the section anisotropy (elliptical, minor axis ventral) plus the quadratic loft law, neither of which the existing taper bricks state. Pure geometry, so I rate FDM reproduction high - an elliptical hollow tapered tube in TPU or PETG is a routine print - but no source prints this section in filament. Caveat: the functional benefit of the flattening (insertion into a gap, preferred fold plane) is my mechanical reading of the reported section, not a measured behaviour; the paper only says the shape mirrors the animal's, and its demonstrated behaviour is whole-body wrapping.
