---
id: blk_faceted_arc_curved_strip_elbow
name: Faceted-arc curved strip elbow
organism: 'none (printed curved beam: the 90 degree bend region between two straight
  legs)'
structure: 'An L-shaped strip 25 mm wide with two 50 mm legs meeting at a 90 degree
  bend of 6.4 mm inner radius, printed at 4.2 or 6.3 mm total thickness as a laminate:
  0.4 mm nylon wall layers outside, one or two continuous-fibre-reinforced nylon layers
  of about 0.9 mm around a 0.8-1.1 mm nylon middle. The bend is either a coarse arc
  of five flat zones (18 degree angular tolerance) or a smooth arc of ninety facets
  (1 degree tolerance).'
function: Carries bending load around a corner without the printed plies peeling apart,
  which is the failure that limits any strip snapped repeatedly through its curve.
  For a brick it is the elbow of a snap ribbon, a curved scraper spine, or the bend
  in a wiping strip that must survive thousands of cycles.
mechanism: In four-point bending the interlaminar tension peaks at the inner surface
  of the 90 degree bend, and the part fails by delamination along the print layers
  rather than by fibre breakage. Breaking the arc into five flat zones raised maximum
  load 10% and delamination strength 6% over the smooth arc, and doubling the continuous-fibre
  laminae raised strength up to 36% but increased total thickness by 50%. Hybridising
  with a stiffer nylon in place of the short-carbon nylon went the other way, lowering
  maximum load 11% and strength 13%, while an on-edge build orientation with brim
  and raft was needed to keep the thin edges down and to lay fibre bundles into the
  curved region.
bio_scale_mm:
- 6.4
- 25.0
print_scale_mm:
- 10.0
- 30.0
fdm_evidence:
- L-shaped curved beams with five-facet and ninety-facet bends, short-carbon-fibre-filled
  nylon plus continuous carbon, glass and high-strength high-temperature glass fibre
  reinforced nylon laminae, continuous filament fabrication stated as an advanced
  fused deposition modelling process on a Markforged Mark Two, Susler and Kazanci
  2024
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: flat zones per bend
  min: 5
  max: 90
  unit: count
  note: 5 facets beat the smooth 90-facet arc by +10% maximum load and +6% delamination
    strength, so low resolution wins here
- name: arc angular tolerance
  min: 1
  max: 18
  unit: deg
  note: 'the slicer knob that sets the facet count: 18 degrees gives five flat zones,
    1 degree gives ninety'
- name: bend inner radius
  min: 6
  max: 12
  unit: mm
  note: source used 6.4 mm; a smaller radius concentrates interlaminar tension, so
    keep it generous on a snap elbow
- name: strip thickness
  min: 4.2
  max: 6.3
  unit: mm
  note: the two tested laminate stacks (T1, T2); doubling the fibre laminae took 4.2
    mm toward 6.3 mm for up to +36% strength
- name: print layer thickness
  min: 0.1
  max: 0.125
  unit: mm
  note: 0.125 mm in Z for continuous-carbon structures and 0.1 mm for glass and strengthened
    glass; these layers are the delamination planes
- name: continuous-fibre laminae
  min: 1
  max: 2
  unit: count
  note: one per 4.2 mm stack, two for the 6.3 mm stack, positioned on each side of
    the nylon middle layer
- name: strip width
  min: 25
  max: 25
  unit: mm
  note: source value, and it scales load capacity directly; 23.75-24 mm of fibre plus
    0.5-0.625 mm nylon floor and roof covers the 25 mm width
- name: leg length
  min: 50
  max: 50
  unit: mm
  note: source value, set by the four-point bending standard rather than by function
references:
- doi: 10.3390/polym16162250
  arxiv: null
  title: Investigation of Delamination Characteristics in 3D-Printed Hybrid Curved
    Composite Beams
  year: 2024
  resolved: true
- doi: 10.1115/1.4050178
  arxiv: null
  title: Effects of Size and Surface Treatment on Fatigue Life of Fused Filament Fabrication
    Manufactured Acrylonitrile Butadiene Styrene Parts
  year: 2021
  resolved: true
tags:
- lock
- stiffen
- scrape
confidence: 0.6
status: rejected
restricted: false
notes: 'Values recorded from the source: 90 degree bend, inner radius 6.4 mm, width
  25 mm, leg length 50 mm, total thickness 4.2 mm (T1) and 6.3 mm (T2); five flat
  zones gave +10% maximum load and +6% delamination strength versus a smooth curved
  region; doubling continuous-fibre laminae gave up to +36% strength for +50% thickness;
  the hybrid stack was -11% maximum load and -13% strength against a non-hybrid using
  stiffer nylon laminae; layer thickness 0.125 mm (carbon) and 0.1 mm (glass); nylon
  wall layers 0.4 mm each, UD fibre layer about 0.9 mm, nylon middle 0.8 mm (T1) or
  1.1 mm (T2); short carbon fibre about 130 um long at 14% mass fraction; fibre prepreg
  melted at 250 C and Onyx printed at 275 C; solid fill at 100% density with 2 wall
  layers, on-edge build with brim and raft removed before test. Absolute peak loads
  in newtons sit in tables beyond the 20,000-character fetch window, so only the percentages
  are recorded, and no snap force, snap time or cleaning fraction appears in this
  source. Material caveat: the printed stock is carbon- and glass-filled nylon on
  a Markforged, not PETG or PLA, so what transfers to this brick class is the geometry
  rule (coarse faceting of a bend beats a smooth arc) and the build-orientation discipline,
  not the laminate strengths; the 100% solid fill is also the opposite of the sparse
  infill a compliant ribbon wants, which is the main doubt on carrying the +10% claim
  across. Second reference is fatigue evidence for the same strip class: Moore rotating-beam
  tests on FFF ABS showed significantly shorter fatigue life for the larger specimen
  size (more defect volume), that acetone vapour treatment cut fatigue life despite
  giving a smooth surface because it caused internal damage, and that sanding was
  insignificant because the extruded filament direction on the surface was parallel
  to the loading direction; that abstract reports no forces in newtons or cycles.
  Overlap: no existing brick covers bend-region delamination of a printed snap strip.'
provenance:
  query: fused filament bistable curved beam
  seed: s006
  source: s2
  worker: s006
  batch: 4
---

# Faceted-arc curved strip elbow

Organism: none (printed curved beam: the 90 degree bend region between two straight legs).

Structure. An L-shaped strip 25 mm wide with two 50 mm legs meeting at a 90 degree bend of 6.4 mm inner radius, printed at 4.2 or 6.3 mm total thickness as a laminate: 0.4 mm nylon wall layers outside, one or two continuous-fibre-reinforced nylon layers of about 0.9 mm around a 0.8-1.1 mm nylon middle. The bend is either a coarse arc of five flat zones (18 degree angular tolerance) or a smooth arc of ninety facets (1 degree tolerance).

Function. Carries bending load around a corner without the printed plies peeling apart, which is the failure that limits any strip snapped repeatedly through its curve. For a brick it is the elbow of a snap ribbon, a curved scraper spine, or the bend in a wiping strip that must survive thousands of cycles.

Mechanism. In four-point bending the interlaminar tension peaks at the inner surface of the 90 degree bend, and the part fails by delamination along the print layers rather than by fibre breakage. Breaking the arc into five flat zones raised maximum load 10% and delamination strength 6% over the smooth arc, and doubling the continuous-fibre laminae raised strength up to 36% but increased total thickness by 50%. Hybridising with a stiffer nylon in place of the short-carbon nylon went the other way, lowering maximum load 11% and strength 13%, while an on-edge build orientation with brim and raft was needed to keep the thin edges down and to lay fibre bundles into the curved region.

Scale: organism 6.4 to 25 mm; proposed brick 10 to 30 mm.

FDM evidence:
- L-shaped curved beams with five-facet and ninety-facet bends, short-carbon-fibre-filled nylon plus continuous carbon, glass and high-strength high-temperature glass fibre reinforced nylon laminae, continuous filament fabrication stated as an advanced fused deposition modelling process on a Markforged Mark Two, Susler and Kazanci 2024

References:
- Investigation of Delamination Characteristics in 3D-Printed Hybrid Curved Composite Beams (2024), doi:10.3390/polym16162250
- Effects of Size and Surface Treatment on Fatigue Life of Fused Filament Fabrication Manufactured Acrylonitrile Butadiene Styrene Parts (2021), doi:10.1115/1.4050178

Notes. Values recorded from the source: 90 degree bend, inner radius 6.4 mm, width 25 mm, leg length 50 mm, total thickness 4.2 mm (T1) and 6.3 mm (T2); five flat zones gave +10% maximum load and +6% delamination strength versus a smooth curved region; doubling continuous-fibre laminae gave up to +36% strength for +50% thickness; the hybrid stack was -11% maximum load and -13% strength against a non-hybrid using stiffer nylon laminae; layer thickness 0.125 mm (carbon) and 0.1 mm (glass); nylon wall layers 0.4 mm each, UD fibre layer about 0.9 mm, nylon middle 0.8 mm (T1) or 1.1 mm (T2); short carbon fibre about 130 um long at 14% mass fraction; fibre prepreg melted at 250 C and Onyx printed at 275 C; solid fill at 100% density with 2 wall layers, on-edge build with brim and raft removed before test. Absolute peak loads in newtons sit in tables beyond the 20,000-character fetch window, so only the percentages are recorded, and no snap force, snap time or cleaning fraction appears in this source. Material caveat: the printed stock is carbon- and glass-filled nylon on a Markforged, not PETG or PLA, so what transfers to this brick class is the geometry rule (coarse faceting of a bend beats a smooth arc) and the build-orientation discipline, not the laminate strengths; the 100% solid fill is also the opposite of the sparse infill a compliant ribbon wants, which is the main doubt on carrying the +10% claim across. Second reference is fatigue evidence for the same strip class: Moore rotating-beam tests on FFF ABS showed significantly shorter fatigue life for the larger specimen size (more defect volume), that acetone vapour treatment cut fatigue life despite giving a smooth surface because it caused internal damage, and that sanding was insignificant because the extruded filament direction on the surface was parallel to the loading direction; that abstract reports no forces in newtons or cycles. Overlap: no existing brick covers bend-region delamination of a printed snap strip.
