---
id: blk_obliquely_inclined_grooming_bristles
name: Obliquely inclined grooming bristles
organism: Hymenoptera grooming combs (ants and bees; morphology measured on Camponotus
  rufifemur)
structure: Rows of cuticular projections and setal brushes whose shafts lean at a
  fixed oblique angle to the surface being cleaned instead of standing normal to it,
  mounted on a notch and spur that meet the appendage at a tilt during the stroke.
function: 'Gives the cleaner a preferred direction: the tips dig into the sensilla
  forest and strip particles on the working stroke, and the array lies down with less
  drag if the appendage moves the other way. It also carries loosened debris along
  the array and concentrates it into the next, finer zone.'
mechanism: Inclined cantilevers deflect easily with the lean and stiffly against it,
  so normal load and tip contact are concentrated in the particle-striking half of
  the cycle; the paper records bristles and combs oriented obliquely to the antennal
  surface during both real and simulated strokes. Inclined hair arrays are described
  as aiding removal by scraping and interdigitation and also the transport and concentration
  of particles. Splayed leaning tips raise the number of contacts per seta, which
  is how the finest fraction ends up held by adhesion in the brush.
bio_scale_mm:
- 0.15
- 0.6
print_scale_mm:
- 15.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: bristle_lean_angle
  min: 15
  max: 60
  unit: deg
  note: 'shaft angle to the cleaned surface. Design envelope only: the source reports
    the oblique attitude qualitatively from video and gives no measured angle.'
- name: array_curvature_radius
  min: 15
  max: 80
  unit: mm
  note: radius of the curved backing that keeps the lean oblique all round a rod;
    the bio counterpart is the concave notch.
- name: setal_pitch
  min: 1.0
  max: 5.0
  unit: mm
  note: centre-to-centre spacing of a leaning array, 2-10 per cm, printable in TPU
    without neighbours merging.
- name: setal_height
  min: 2.0
  max: 8.0
  unit: mm
  note: free length of the inclined cantilever; together with pitch it sets the deflection
    asymmetry between the two stroke directions.
- name: setal_base_diameter
  min: 0.4
  max: 1.6
  unit: mm
  note: bio hairs are tapered or conical and gaps were measured surface-to-surface
    5 um below the tip; the printed seta keeps the taper.
- name: stroke_speed
  min: 1
  max: 30
  unit: mm/s
  note: simulated strokes in the source ran at 1 mm/s; the upper bound is a practical
    cobot wiping speed.
references:
- doi: 10.1098/rsos.150129
  arxiv: null
  title: Functional morphology and efficiency of the antenna cleaner in Camponotus
    rufifemur ants
  year: 2015
  resolved: true
tags:
- brush
- scrape
- wipe
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'Most directly printable of the three (a leaning setal array is a pure geometry
  choice) but the weakest-evidenced: the oblique orientation is stated qualitatively,
  not measured, and the claim about inclined hairs aiding transport rests on a reference
  cited inside the source that I did not see, so it carries only one verifiable DOI.
  Overlaps pad_bristle (grooming setae and combs) and, in effect, blk_snake_scale,
  since leaning setae give anisotropic drag; unlike snake ventral scales these are
  flexible cantilevers on a curved backing, and the job is particle stripping plus
  transport, not locomotion. No printed version in any source here. print_scale_mm
  15-50 mm chosen as a curved insert that wraps a finger or fingertip. The bee paper
  in this seed''s hits (doi 10.1007/s42235-025-00755-z) is title-only with an empty
  abstract, so it is not cited; the organism line generalises to bees from the source''s
  own statement that similar cleaners occur in other insects, and the verifier should
  check that paper.'
provenance:
  query: insect antenna cleaning comb mechanics
  seed: s081
  source: s2
  worker: s081
  batch: 1
---

# Obliquely inclined grooming bristles

Organism: Hymenoptera grooming combs (ants and bees; morphology measured on Camponotus rufifemur).

Structure. Rows of cuticular projections and setal brushes whose shafts lean at a fixed oblique angle to the surface being cleaned instead of standing normal to it, mounted on a notch and spur that meet the appendage at a tilt during the stroke.

Function. Gives the cleaner a preferred direction: the tips dig into the sensilla forest and strip particles on the working stroke, and the array lies down with less drag if the appendage moves the other way. It also carries loosened debris along the array and concentrates it into the next, finer zone.

Mechanism. Inclined cantilevers deflect easily with the lean and stiffly against it, so normal load and tip contact are concentrated in the particle-striking half of the cycle; the paper records bristles and combs oriented obliquely to the antennal surface during both real and simulated strokes. Inclined hair arrays are described as aiding removal by scraping and interdigitation and also the transport and concentration of particles. Splayed leaning tips raise the number of contacts per seta, which is how the finest fraction ends up held by adhesion in the brush.

Scale: organism 0.15 to 0.6 mm; proposed brick 15 to 50 mm.

References:
- Functional morphology and efficiency of the antenna cleaner in Camponotus rufifemur ants (2015), doi:10.1098/rsos.150129

Notes. Most directly printable of the three (a leaning setal array is a pure geometry choice) but the weakest-evidenced: the oblique orientation is stated qualitatively, not measured, and the claim about inclined hairs aiding transport rests on a reference cited inside the source that I did not see, so it carries only one verifiable DOI. Overlaps pad_bristle (grooming setae and combs) and, in effect, blk_snake_scale, since leaning setae give anisotropic drag; unlike snake ventral scales these are flexible cantilevers on a curved backing, and the job is particle stripping plus transport, not locomotion. No printed version in any source here. print_scale_mm 15-50 mm chosen as a curved insert that wraps a finger or fingertip. The bee paper in this seed's hits (doi 10.1007/s42235-025-00755-z) is title-only with an empty abstract, so it is not cited; the organism line generalises to bees from the source's own statement that similar cleaners occur in other insects, and the verifier should check that paper.
