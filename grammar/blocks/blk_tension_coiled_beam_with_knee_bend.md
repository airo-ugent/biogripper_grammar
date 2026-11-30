---
id: blk_tension_coiled_beam_with_knee_bend
name: Tension-coiled beam with knee bend
organism: Pieris canidia and other Lepidoptera (quasi-1D elastica model)
structure: A slender planar beam with a tapering cross-section, a natural curvature
  that varies smoothly along its length and peaks at one point (the knee), and an
  internal muscle line running its underside that applies axial tension.
function: One organ must rest as a tight 3-4 turn coil under the head and open into
  a nearly straight tube whose knee lets the tip sweep a far larger area while feeding.
  Stowing needs no pressure, only muscle tension.
mechanism: Raising axial line tension in a beam with programmed spontaneous curvature
  walks it through a family of equilibrium shapes, from a loose 2-turn coil to a tight
  3-4 turn coil; the base angle and curvature must be co-ordinated with the tension
  or the shape self-intersects. A local maximum of spontaneous curvature creates the
  knee, which is what allows the distal region to pivot forward and back, and removing
  the knee is what allows a fully straight piercing extension. Releasing tension uncoils
  back to the loose state on elasticity alone, the cycle being quasi-static with about
  1 s uncoiling and 2.5 s coiling.
bio_scale_mm:
- 10.0
- 50.0
print_scale_mm:
- 40.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: coil turns, loose to tight
  min: 1
  max: 4
  unit: turns
  note: 'two discrete stowed states: 1-2 turns from elasticity alone, 3-4 turns under
    line tension'
- name: spontaneous curvature profile
  min: null
  max: null
  unit: 1/mm
  note: smooth distributed function with one local maximum; model constants (mm^-1)
    stripped from the retrieved text
- name: knee position
  min: null
  max: null
  unit: fraction of length
  note: single localized curvature peak in the proximal-to-mid region; numeric arc-length
    value stripped from the retrieved text
- name: line tension decay rate
  min: null
  max: null
  unit: 1/mm
  note: tension falls along the beam with the tapering muscle cross-section; fitted
    rate stripped
- name: section taper
  min: null
  max: null
  unit: area vs arc length
  note: area decreases base to tip, which is what forces curvature and rigidity to
    be length-dependent
- name: uncoiling time
  min: 1
  max: 1
  unit: s
  note: 'dynamic, not geometric: observed uncoiling duration quoted by the model paper;
    coiling ~2.5 s'
- name: base feed angle
  min: null
  max: null
  unit: deg
  note: initial tangent angle acts as a second control input; set by the stipes/basal
    muscles at the root of the brick
references:
- doi: null
  arxiv: '1311.1555'
  title: Manipulate the coiling and uncoiling movements of Lepidoptera proboscis by
    its conformation optimizing
  year: 2013
  resolved: true
- doi: 10.1016/j.actbio.2025.09.034
  arxiv: null
  title: The crescent cross-section and dichotomous chitin structure make the proboscis
    of butterflies and moths a hydraulic spring.
  year: 2025
  resolved: true
tags:
- reach
- lock
- stiffen
confidence: 0.75
status: verified
restricted: false
notes: 'Printable as a passive shape-switching segment: cast the pre-curvature into
  the printed centreline (a wavy spine whose local peak is the knee) and run one tendon
  through a groove; pulling the tendon coils and stiffens it, releasing lets it spring
  back to the loose state. Overlap: route (tendon routing) and spool (take-up) supply
  the drive; jamming_string is the existing tension-stiffening brick but is granular/beaded
  rather than a continuous pre-curved beam; return_strip is the elastic return; flexure
  is a single hinge where this is a distributed curvature. The knee is a design decision,
  not a free win: the model shows a knee-bent beam cannot straighten fully, so include
  it only when the tip needs the extra sweep and omit it for straight-line piercing/reaching.
  No print or robot build in the source (pure model plus published measurements),
  hence empty evidence lists. bio_scale_mm [10,50] estimated as in card 1; all fitted
  constants were stripped from the extracted text.'
provenance:
  query: butterfly proboscis coiling uncoiling
  seed: s133
  source: s2
  worker: s133
  batch: 1
---

# Tension-coiled beam with knee bend

Organism: Pieris canidia and other Lepidoptera (quasi-1D elastica model).

Structure. A slender planar beam with a tapering cross-section, a natural curvature that varies smoothly along its length and peaks at one point (the knee), and an internal muscle line running its underside that applies axial tension.

Function. One organ must rest as a tight 3-4 turn coil under the head and open into a nearly straight tube whose knee lets the tip sweep a far larger area while feeding. Stowing needs no pressure, only muscle tension.

Mechanism. Raising axial line tension in a beam with programmed spontaneous curvature walks it through a family of equilibrium shapes, from a loose 2-turn coil to a tight 3-4 turn coil; the base angle and curvature must be co-ordinated with the tension or the shape self-intersects. A local maximum of spontaneous curvature creates the knee, which is what allows the distal region to pivot forward and back, and removing the knee is what allows a fully straight piercing extension. Releasing tension uncoils back to the loose state on elasticity alone, the cycle being quasi-static with about 1 s uncoiling and 2.5 s coiling.

Scale: organism 10 to 50 mm; proposed brick 40 to 140 mm.

References:
- Manipulate the coiling and uncoiling movements of Lepidoptera proboscis by its conformation optimizing (2013), arXiv:1311.1555
- The crescent cross-section and dichotomous chitin structure make the proboscis of butterflies and moths a hydraulic spring. (2025), doi:10.1016/j.actbio.2025.09.034

Notes. Printable as a passive shape-switching segment: cast the pre-curvature into the printed centreline (a wavy spine whose local peak is the knee) and run one tendon through a groove; pulling the tendon coils and stiffens it, releasing lets it spring back to the loose state. Overlap: route (tendon routing) and spool (take-up) supply the drive; jamming_string is the existing tension-stiffening brick but is granular/beaded rather than a continuous pre-curved beam; return_strip is the elastic return; flexure is a single hinge where this is a distributed curvature. The knee is a design decision, not a free win: the model shows a knee-bent beam cannot straighten fully, so include it only when the tip needs the extra sweep and omit it for straight-line piercing/reaching. No print or robot build in the source (pure model plus published measurements), hence empty evidence lists. bio_scale_mm [10,50] estimated as in card 1; all fitted constants were stripped from the extracted text.
