---
id: blk_gastropod_rasping_ribbon_on_chitin
name: Gastropod rasping ribbon on chitin membrane
organism: Gastropoda (snails and slugs), radula-bearing Mollusca
structure: A narrow, flexible chitinous ribbon carrying many transverse rows of small
  teeth, stretched along its length over a stiffer internal support. Each row spans
  the ribbon width with a handful of teeth and the rows repeat in series, so the working
  face is a band rather than a single point.
function: The ribbon is pressed onto a surface and stroked across it, lifting algae,
  films and soft food material off rock, shell or plant tissue. Because the working
  face is a thin sheet, one organ serves flat, convex and pitted substrates.
mechanism: 'The compliant membrane keeps the whole tooth band in contact instead of
  only the tallest asperity, so the applied normal load spreads over several rows
  at once. Each row takes a shallow cut and is then moved out of the contact path
  while a fresh row advances into it, which keeps cutting at sharp tips instead of
  worn ones. The rearward rake of the teeth makes the stroke directional: strong engagement
  on the pull, low resistance on the return.'
bio_scale_mm:
- 1.0
- 40.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: ribbon_width_mm
  min: 20.0
  max: 60.0
  unit: mm
  note: proposed pad width across the finger; spans a bowl wall or a pipe
- name: ribbon_thickness_mm
  min: 1.5
  max: 4.0
  unit: mm
  note: proposed; thin enough to bend over a curved target, thick enough for tooth
    roots
- name: tooth_row_pitch_mm
  min: 1.0
  max: 5.0
  unit: mm
  note: proposed; lower bound set by 0.4 mm nozzle feature resolution, not by the
    source
- name: tooth_height_mm
  min: 1.0
  max: 4.0
  unit: mm
  note: proposed; wear depth available before the tip loses its set
- name: tooth_rake_angle_deg
  min: 20.0
  max: 60.0
  unit: deg
  note: proposed; rearward tilt that gives the directional stroke
- name: rows_per_pad
  min: 5.0
  max: 30.0
  unit: count
  note: proposed; analogues the repeating rows of the ribbon
- name: target_curvature_radius_mm
  min: 20.0
  max: 120.0
  unit: mm
  note: proposed; substrate radius the pad should conform to without support
references:
- doi: 10.1116/6.0003672
  arxiv: null
  title: 'Performance of biological food processing interfaces: Perspectives on the
    science of mollusc radula'
  year: 2024
  resolved: true
tags:
- scrape
- wipe
- conform
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps blk_snake_scale (pad_scales) on directional friction, but differs
  in that the teeth sit in a thin membrane that conforms over a curved substrate and
  that rows advance into the contact path; nearest registry home is pad_bristle, which
  has no source card. Mechanism is from the 2024 review abstract only (chitinous membrane,
  teeth, supporting structures; complex three-dimensional motion during feeding);
  no dimensions, no printed model and no process are reported there, so bio_scale_mm
  is an order-of-magnitude estimate for a whole radular ribbon and every parameter
  value is my proposed design span, not a source measurement. No FDM or other print
  evidence exists in this seed, so both evidence lists are empty: a plain mechanical
  argument is that a 1 to 5 mm pitched sawtooth band prints pad-down in TPU 95A on
  a 0.4 mm nozzle, the same argument already accepted for pad_scales. Actuation list
  is a design mapping, not a source claim: jaw closing supplies the normal force,
  a tendon supplies the stroke, return is passive. Only one of ten seed hits carried
  an abstract, and this review has a 2025 erratum (10.1116/6.0004726), so quotations
  from the 2024 text may be amended.'
provenance:
  query: mollusc radula scraping mechanics
  seed: s067
  source: crossref
  worker: s067
  batch: 1
---

# Gastropod rasping ribbon on chitin membrane

Organism: Gastropoda (snails and slugs), radula-bearing Mollusca.

Structure. A narrow, flexible chitinous ribbon carrying many transverse rows of small teeth, stretched along its length over a stiffer internal support. Each row spans the ribbon width with a handful of teeth and the rows repeat in series, so the working face is a band rather than a single point.

Function. The ribbon is pressed onto a surface and stroked across it, lifting algae, films and soft food material off rock, shell or plant tissue. Because the working face is a thin sheet, one organ serves flat, convex and pitted substrates.

Mechanism. The compliant membrane keeps the whole tooth band in contact instead of only the tallest asperity, so the applied normal load spreads over several rows at once. Each row takes a shallow cut and is then moved out of the contact path while a fresh row advances into it, which keeps cutting at sharp tips instead of worn ones. The rearward rake of the teeth makes the stroke directional: strong engagement on the pull, low resistance on the return.

Scale: organism 1 to 40 mm; proposed brick 30 to 70 mm.

References:
- Performance of biological food processing interfaces: Perspectives on the science of mollusc radula (2024), doi:10.1116/6.0003672

Notes. Overlaps blk_snake_scale (pad_scales) on directional friction, but differs in that the teeth sit in a thin membrane that conforms over a curved substrate and that rows advance into the contact path; nearest registry home is pad_bristle, which has no source card. Mechanism is from the 2024 review abstract only (chitinous membrane, teeth, supporting structures; complex three-dimensional motion during feeding); no dimensions, no printed model and no process are reported there, so bio_scale_mm is an order-of-magnitude estimate for a whole radular ribbon and every parameter value is my proposed design span, not a source measurement. No FDM or other print evidence exists in this seed, so both evidence lists are empty: a plain mechanical argument is that a 1 to 5 mm pitched sawtooth band prints pad-down in TPU 95A on a 0.4 mm nozzle, the same argument already accepted for pad_scales. Actuation list is a design mapping, not a source claim: jaw closing supplies the normal force, a tendon supplies the stroke, return is passive. Only one of ten seed hits carried an abstract, and this review has a 2025 erratum (10.1116/6.0004726), so quotations from the 2024 text may be amended.
