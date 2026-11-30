---
id: blk_curvature_graded_armor_tile_thickness
name: Curvature-graded armor tile thickness
organism: Ostracioidea (boxfishes, cowfishes, trunkfishes)
structure: 'Five tile types sort by body region rather than by species: the highest-curvature
  ridge tiles, ordinary edge tiles, abdominal tiles that are largest in every dimension
  but flattest in aspect ratio, head/pectoral tiles in between, and opening-rim tiles
  that are smallest and steepest. Edge and horn tiles are consistently thicker than
  flat-region tiles.'
function: 'Keeps protection constant across very different carapace shapes: species
  with low, flat-sided bodies get edge tiles with a higher thickness-to-width ratio,
  so the ridges - the weak points of a box-shaped shell - are never the place the
  shield fails.'
mechanism: 'Bending stiffness of a plate rises steeply with its thickness, so a small
  local increase in tile thickness is a cheap way to place stiffness exactly where
  curvature and bending moment are highest, with no added part and little added mass.
  Thickness grows sub-linearly with body size (scaling exponent about 0.36) while
  area grows isometrically, so aspect ratio declines slightly with size (allometric
  slope about -0.14): bigger tiles get proportionally flatter.'
bio_scale_mm:
- 7.0
- 28.0
print_scale_mm:
- 25.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
parameters:
- name: flat-region tile aspect ratio
  min: 0.2
  max: 0.3
  unit: '-'
  note: thickness/width median for tiles on flat carapace sides
- name: edge-region tile aspect ratio
  min: 0.3
  max: 0.4
  unit: '-'
  note: same ratio for ridge/edge tiles, i.e. a 1.3-2x stiffness lever over the flat
    field
- name: tile thickness scaling exponent
  min: 0.36
  max: 0.36
  unit: '-'
  note: regression of thickness on carapace surface area (CI 0.20-0.59 both regions)
- name: aspect-ratio allometry
  min: -0.15
  max: -0.12
  unit: '-'
  note: 'negative: keep the soft field flatter than the ridge as the brick grows'
- name: thickness ramp inside one brick
  min: 1.0
  max: 3.0
  unit: mm
  note: 'my FDM proposal: 1 mm conformable tile field, 3 mm stiff ridge; not from
    the source'
- name: ridge tile across-width
  min: 3
  max: 8
  unit: mm
  note: derived as in card 1; ridge tiles are the smaller of the two regional types
- name: flat tile across-width
  min: 5
  max: 11
  unit: mm
  note: derived; flat-region tiles have the larger area
- name: curvature threshold that triggers grading
  min: null
  max: null
  unit: 1/mm
  note: source reports edge tiles occupy the highest Gaussian and mean curvature regions
    but gives no numeric cut-off; derive it from the brick's own surface mesh
references:
- doi: 10.1038/s42003-024-07119-z
  arxiv: null
  title: Comparative architecture of the tessellated boxfish (Ostracioidea) carapace
  year: 2024
  resolved: true
tags:
- stiffen
- conform
- scrape
confidence: 0.8
status: verified
restricted: false
notes: 'The transferable rule for the template library: generate tile thickness from
  local surface curvature of the pad, so one printed part carries a stiff scraping
  ridge and a soft wiping field. Highest confidence of the seed because the grading
  is pure geometry that any slicer or generator can reproduce in TPU/PETG. Overlaps
  brick pad_plain (same contact-patch envelope, uniform instead of graded) and flexure
  (both place compliance by geometry, but this brick does it by thickness rather than
  by a hinge). Aracana is an explicit counter-example in the source: its keel makes
  edge tiles smaller than flat tiles, so the rule is a trend, not a law. No print
  evidence in any hit; print_scale_mm is my own assumption for a fingertip pad.'
provenance:
  query: boxfish carapace scute
  seed: s047
  source: s2
  worker: s047
  batch: 1
---

# Curvature-graded armor tile thickness

Organism: Ostracioidea (boxfishes, cowfishes, trunkfishes).

Structure. Five tile types sort by body region rather than by species: the highest-curvature ridge tiles, ordinary edge tiles, abdominal tiles that are largest in every dimension but flattest in aspect ratio, head/pectoral tiles in between, and opening-rim tiles that are smallest and steepest. Edge and horn tiles are consistently thicker than flat-region tiles.

Function. Keeps protection constant across very different carapace shapes: species with low, flat-sided bodies get edge tiles with a higher thickness-to-width ratio, so the ridges - the weak points of a box-shaped shell - are never the place the shield fails.

Mechanism. Bending stiffness of a plate rises steeply with its thickness, so a small local increase in tile thickness is a cheap way to place stiffness exactly where curvature and bending moment are highest, with no added part and little added mass. Thickness grows sub-linearly with body size (scaling exponent about 0.36) while area grows isometrically, so aspect ratio declines slightly with size (allometric slope about -0.14): bigger tiles get proportionally flatter.

Scale: organism 7 to 28 mm; proposed brick 25 to 45 mm.

References:
- Comparative architecture of the tessellated boxfish (Ostracioidea) carapace (2024), doi:10.1038/s42003-024-07119-z

Notes. The transferable rule for the template library: generate tile thickness from local surface curvature of the pad, so one printed part carries a stiff scraping ridge and a soft wiping field. Highest confidence of the seed because the grading is pure geometry that any slicer or generator can reproduce in TPU/PETG. Overlaps brick pad_plain (same contact-patch envelope, uniform instead of graded) and flexure (both place compliance by geometry, but this brick does it by thickness rather than by a hinge). Aracana is an explicit counter-example in the source: its keel makes edge tiles smaller than flat tiles, so the rule is a trend, not a law. No print evidence in any hit; print_scale_mm is my own assumption for a fingertip pad.
