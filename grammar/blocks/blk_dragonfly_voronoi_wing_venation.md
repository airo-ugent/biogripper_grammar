---
id: blk_dragonfly_voronoi_wing_venation
name: Dragonfly Voronoi wing venation
organism: 'Dragonfly (Odonata: Anisoptera), wing venation - primary veins with the
  mesh of secondary veins between them'
structure: Primary veins run from the wing base to the margin and secondary veins
  link them into cells whose size and density change from one region of the membrane
  to another. The paper reproduces this as a weighted centroidal Voronoi pattern whose
  weight direction and seed density are set region by region.
function: The vein network gives the thin membrane a stiffness distribution instead
  of a uniform stiffness, so it twists and bends in a controlled way while flapping
  and does not buckle.
mechanism: 'Local compliance follows cell geometry rather than material: weighting
  the Voronoi seeds toward the anterior base concentrates beam there and raises the
  natural frequency of the first (twist) mode relative to the second (bend) mode.
  The same filament and the same film produce different wings, because only the printed
  pattern changes, so a printed skin can be graded in-plane by geometry alone.'
bio_scale_mm:
- 50.0
- 100.0
print_scale_mm:
- 30.0
- 60.0
fdm_evidence:
- wing venation frames printed directly onto thin film by a fused deposition modeling
  (FDM) printer with a heated bed, polypropylene (PP) filament on PP film, Saito 2021
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: sheet_length_mm
  min: 100
  max: 100
  unit: mm
  note: wing models the paper printed (100 x 50 mm)
- name: sheet_width_mm
  min: 50
  max: 50
  unit: mm
  note: same models
- name: vein_beam_width_mm
  min: null
  max: null
  unit: mm
  note: source states a printed vein cannot be smaller than the nozzle diameter; the
    nozzle value is not in our excerpt
- name: venation_weight_direction
  min: null
  max: null
  unit: '-'
  note: 'three variants printed: anterior-basal (AB), unweighted homogeneous (HG),
    posterior-apical (PA)'
- name: first_twist_mode_Hz
  min: 9.5
  max: 17
  unit: Hz
  note: AB 14, HG 10, PA 9.5
- name: second_bend_mode_Hz
  min: 16
  max: 17
  unit: Hz
  note: 17 / 16 / 16 Hz for AB / HG / PA
- name: thrust_gain_pct
  min: 36
  max: 36
  unit: '%'
  note: AB-type venation gave roughly 36% higher flapping thrust than HG and PA
- name: membrane_modulus_GPa
  min: 1.34
  max: 1.34
  unit: GPa
  note: PP used in the FE modal model (Poisson 0.392, 899 kg/m3)
references:
- doi: 10.1038/s41598-021-98242-y
  arxiv: null
  title: Insect wing 3D printing
  year: 2021
  resolved: true
tags:
- conform
- stiffen
confidence: 0.8
status: verified
restricted: false
notes: 'Only qualitative/mechanical values reported: 100 x 50 mm wings, +36% thrust
  for AB venation, twist/bend modes 14/17, 10/16, 9.5/16 Hz; no force, snap or cleaning
  measurement in the paper. bio_scale 50-100 mm is the printed insect-scale wing size
  the paper reports (no real dragonfly wing length is given), not a measured biological
  value. print_scale 30-60 mm chosen as a fingertip or palm liner patch large enough
  that cells stay above the nozzle-limited minimum vein width. Overlaps pad_core (out-of-plane
  lamella / spring-array / auxetic rib grading) and fin_ray (ribs carrying a membrane):
  venation is a third grading geometry, an in-plane cell network, and the FDM parameter
  is seed density plus weight direction instead of rib height. Caveat: the source
  prints PP vein beams on a PP film, i.e. the same material both sides, so the stiffness
  contrast comes only from beam vs membrane thickness; in TPU 95A that contrast nearly
  vanishes and the brick needs PETG/PLA beams over a TPU film or a two-material print.
  Overlap classes of this batch: insect mechanism, FDM build, named family and body
  part.'
provenance:
  query: bioinspired seed hooks 3D printed
  seed: c004
  source: openalex
  worker: c004
  batch: 4
---

# Dragonfly Voronoi wing venation

Organism: Dragonfly (Odonata: Anisoptera), wing venation - primary veins with the mesh of secondary veins between them.

Structure. Primary veins run from the wing base to the margin and secondary veins link them into cells whose size and density change from one region of the membrane to another. The paper reproduces this as a weighted centroidal Voronoi pattern whose weight direction and seed density are set region by region.

Function. The vein network gives the thin membrane a stiffness distribution instead of a uniform stiffness, so it twists and bends in a controlled way while flapping and does not buckle.

Mechanism. Local compliance follows cell geometry rather than material: weighting the Voronoi seeds toward the anterior base concentrates beam there and raises the natural frequency of the first (twist) mode relative to the second (bend) mode. The same filament and the same film produce different wings, because only the printed pattern changes, so a printed skin can be graded in-plane by geometry alone.

Scale: organism 50 to 100 mm; proposed brick 30 to 60 mm.

FDM evidence:
- wing venation frames printed directly onto thin film by a fused deposition modeling (FDM) printer with a heated bed, polypropylene (PP) filament on PP film, Saito 2021

References:
- Insect wing 3D printing (2021), doi:10.1038/s41598-021-98242-y

Notes. Only qualitative/mechanical values reported: 100 x 50 mm wings, +36% thrust for AB venation, twist/bend modes 14/17, 10/16, 9.5/16 Hz; no force, snap or cleaning measurement in the paper. bio_scale 50-100 mm is the printed insect-scale wing size the paper reports (no real dragonfly wing length is given), not a measured biological value. print_scale 30-60 mm chosen as a fingertip or palm liner patch large enough that cells stay above the nozzle-limited minimum vein width. Overlaps pad_core (out-of-plane lamella / spring-array / auxetic rib grading) and fin_ray (ribs carrying a membrane): venation is a third grading geometry, an in-plane cell network, and the FDM parameter is seed density plus weight direction instead of rib height. Caveat: the source prints PP vein beams on a PP film, i.e. the same material both sides, so the stiffness contrast comes only from beam vs membrane thickness; in TPU 95A that contrast nearly vanishes and the brick needs PETG/PLA beams over a TPU film or a two-material print. Overlap classes of this batch: insect mechanism, FDM build, named family and body part.
