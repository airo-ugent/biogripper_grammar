---
id: blk_yoshimura_hexagonal_facet_bellows_sleeve
name: Yoshimura hexagonal-facet bellows sleeve
organism: none - rigid-origami pattern (Yoshimura variant); no biological structure
  is claimed by the source
structure: A short sleeve whose wall is a repeating network of faceted folds closing
  on flat base lands at both ends, with the port or cord anchor on the mid-band so
  both lands stay usable. Liu 2021 uses identical hexagonal facets laid directly onto
  the air-wall instead of the standard triangular Yoshimura facets.
function: As an organism there is none; in the device the sleeve turns a pressure
  or cord pull into pure axial extension and contraction while refusing to bulge or
  twist around its circumference, behaving as a bellows that keeps its orientation.
  Constrained at one end, that linear stroke becomes a joint rotation.
mechanism: The fold network has a small elastic constant along the axis and intrinsically
  high circumferential bending rigidity, so stiffness is strongly anisotropic by geometry
  alone, with no material change and no hinge part. Swapping triangular facets for
  hexagons removes the extruding vertices of the standard pattern and with them the
  stress concentration at those vertices, the same failure point a printed fold line
  finds. Two sleeves acting in parallel, one extended and one contracted against an
  anchor, bent the unit 47 to 48 degrees at a low profile.
bio_scale_mm:
- 2.9
- 42.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- pneumatic
- passive
parameters:
- name: sleeve height
  min: 42
  max: 42
  unit: mm
  note: H in Liu 2021 Table 1
- name: origami section height
  min: 13
  max: 13
  unit: mm
  note: Ho, the faceted part of the wall; the rest is base land
- name: facet wall thickness
  min: 0.5
  max: 0.5
  unit: mm
  note: blow-moulded sheet gauge; a printed wall lands nearer 0.8-1.2 mm and is stiffer,
    so scale the facet grid up as a group or drop a facet row
- name: facet dihedral angle
  min: 65.6
  max: 65.6
  unit: deg
  note: alpha, between two trapezoid facets at rest (Liu 2021)
- name: facet circumcircle diameter
  min: 20
  max: 20
  unit: mm
  note: D, i.e. sleeve bore/OD scale
- name: facet short parallel side
  min: 2.9
  max: 2.9
  unit: mm
  note: a; at the small end of what an FDM fold line can hold, likely the binding
    constraint on print fidelity
- name: facet long parallel side
  min: 15.1
  max: 15.1
  unit: mm
  note: b
- name: axial stroke
  min: 30
  max: 55
  unit: mm
  note: 'Liu 2021: 30 mm contraction at 70 kPa (below atmosphere) and 55 mm extension
    at 185 kPa. These exceed the 13 mm faceted section, so they are probably per stacked
    pair; the 20k-character extract does not resolve it, and the numbers came from
    a batch run of 500 units'
references:
- doi: 10.3389/frobt.2021.614623
  arxiv: null
  title: A Compact Soft Robotic Wrist Brace With Origami Actuators
  year: 2021
  resolved: true
- doi: 10.1002/aisy.202500520
  arxiv: null
  title: An Origami‐Inspired Cable‐Driven Continuum Robot
  year: 2025
  resolved: true
- doi: 10.1109/tmrb.2025.3527713
  arxiv: null
  title: A Novel Deployable and Stiffness-Variable Homecare Hyper-Redundant Robot
    Based on the Origami Mechanism
  year: 2025
  resolved: true
tags:
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'Non-biological card, filed deliberately: batch-1 class list includes compliant
  mechanisms origami and prosthetics, and the registry already accepts a non-biological
  flexure brick, but the organism field says so explicitly. If the curator requires
  biology, this is the geometry a faceted biological sleeve would approximate, which
  I could not verify here, so do not attach an animal to it on my authority. bio_scale_mm
  is not an organism size: it is the source''s own pattern scale, 2.9 mm facet side
  to 42 mm sleeve height. Overlaps flexure (single compliant hinge) and, more strongly,
  seeds s195 (Yoshimura origami robot, arxiv) and s208 (living hinge PETG fatigue)
  in this same batch, which probably reach the identical geometry; check those before
  promoting. Evidence is weak for our rules: Liu''s actuators are EVA sheet blow-moulded,
  which is neither FDM nor a print at all, hence empty print-evidence lists; Tang
  2025 and Gong 2025 show the same origami skeleton driven by cables or by hybrid
  actuation, which is why tendon is listed first. Confidence is capped at 0.55 because
  a 0.5 mm faceted wall with a 2.9 mm facet edge is at the FDM resolution limit as
  dimensioned, and thickening it to print changes the axial stiffness the card is
  about.'
provenance:
  query: origami wrist joint robot
  seed: s150
  source: s2
  worker: s150
  batch: 1
---

# Yoshimura hexagonal-facet bellows sleeve

Organism: none - rigid-origami pattern (Yoshimura variant); no biological structure is claimed by the source.

Structure. A short sleeve whose wall is a repeating network of faceted folds closing on flat base lands at both ends, with the port or cord anchor on the mid-band so both lands stay usable. Liu 2021 uses identical hexagonal facets laid directly onto the air-wall instead of the standard triangular Yoshimura facets.

Function. As an organism there is none; in the device the sleeve turns a pressure or cord pull into pure axial extension and contraction while refusing to bulge or twist around its circumference, behaving as a bellows that keeps its orientation. Constrained at one end, that linear stroke becomes a joint rotation.

Mechanism. The fold network has a small elastic constant along the axis and intrinsically high circumferential bending rigidity, so stiffness is strongly anisotropic by geometry alone, with no material change and no hinge part. Swapping triangular facets for hexagons removes the extruding vertices of the standard pattern and with them the stress concentration at those vertices, the same failure point a printed fold line finds. Two sleeves acting in parallel, one extended and one contracted against an anchor, bent the unit 47 to 48 degrees at a low profile.

Scale: organism 2.9 to 42 mm; proposed brick 20 to 60 mm.

References:
- A Compact Soft Robotic Wrist Brace With Origami Actuators (2021), doi:10.3389/frobt.2021.614623
- An Origami‐Inspired Cable‐Driven Continuum Robot (2025), doi:10.1002/aisy.202500520
- A Novel Deployable and Stiffness-Variable Homecare Hyper-Redundant Robot Based on the Origami Mechanism (2025), doi:10.1109/tmrb.2025.3527713

Notes. Non-biological card, filed deliberately: batch-1 class list includes compliant mechanisms origami and prosthetics, and the registry already accepts a non-biological flexure brick, but the organism field says so explicitly. If the curator requires biology, this is the geometry a faceted biological sleeve would approximate, which I could not verify here, so do not attach an animal to it on my authority. bio_scale_mm is not an organism size: it is the source's own pattern scale, 2.9 mm facet side to 42 mm sleeve height. Overlaps flexure (single compliant hinge) and, more strongly, seeds s195 (Yoshimura origami robot, arxiv) and s208 (living hinge PETG fatigue) in this same batch, which probably reach the identical geometry; check those before promoting. Evidence is weak for our rules: Liu's actuators are EVA sheet blow-moulded, which is neither FDM nor a print at all, hence empty print-evidence lists; Tang 2025 and Gong 2025 show the same origami skeleton driven by cables or by hybrid actuation, which is why tendon is listed first. Confidence is capped at 0.55 because a 0.5 mm faceted wall with a 2.9 mm facet edge is at the FDM resolution limit as dimensioned, and thickening it to print changes the axial stiffness the card is about.
