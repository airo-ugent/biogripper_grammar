---
id: blk_crossed_helical_fibre_wrap_magic_angle
name: Crossed-helical fibre wrap, magic angle
organism: Annelid hydrostats (Lumbricus terrestris, Nereis virens) and actiniarian
  column
structure: The body wall carries two thin sheets of collagenous connective-tissue
  fibres wound as opposing right- and left-handed helices around the fluid core, with
  circular, longitudinal and obliquely striated muscle between them. It is a reinforcement
  shell, not a muscle, and it does not contract.
function: It constrains how a pressurized tube may change shape, so the animal can
  elongate, shorten and bend smoothly while keeping its volume, and it stops the body
  from twisting or bulging under muscle pressure.
mechanism: One turn of inextensible helical fibre encloses maximum volume at 54 deg
  44 min to the axis, so a wrap close to that angle has little slack and any further
  length change must stretch stiff fibre or raise pressure, which is what makes the
  section resist bending. Opposite hands cancel torsion while the helix pitch still
  changes during elongation, whereas an orthogonal circular-plus-longitudinal wrap
  resists both length change and bending until it fails by kinking. Off the magic
  angle the wrap has slack and the section stays compliant, so fibre orientation alone
  sets the stiffness.
bio_scale_mm:
- 1.0
- 10.0
print_scale_mm:
- 25.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- hydraulic
parameters:
- name: helix wrap angle to long axis
  min: 20
  max: 80
  unit: deg
  note: 'Kier 2012: enclosed volume is maximal at 54 deg 44 min. Ellers 2025: a crossed
    wrap at 54.7 deg can carry the whole hoop plus longitudinal stress of a pressurized
    cylinder, hoop stress being twice longitudinal'
- name: relative enclosed volume
  min: 0.2
  max: 0.9
  unit: ratio
  note: 'actual volume over max enclosable by the wrap. Kier 2012 after Clark and
    Cowey: small relative volume leaves slack and gives wide elongation range; near
    1.0 the section locks'
- name: length-to-diameter ratio of wrapped section
  min: 1
  max: 8
  unit: ratio
  note: 'Kier 2012 dr/dl = -r/2l: elongate cylinders turn a small diameter change
    into a large length change, squid tentacle 25 percent diameter drop for about
    80 percent length gain'
- name: handedness layers
  min: 2
  max: 4
  unit: count
  note: paired right- and left-handed sheets; a single hand leaves torsion, an orthogonal
    two-layer wrap kinks in bending
- name: wrap turns per segment
  min: 1
  max: 6
  unit: count
  note: mine; more turns give smoother bending and finer control of the locked length
- name: overwrap line or tendon diameter
  min: 0.8
  max: 3.0
  unit: mm
  note: mine; printable band for laying PETG filament or a Dyneema tendon over a TPU
    95A core at 0.4 mm resolution
- name: core diameter before wrapping
  min: 8
  max: 40
  unit: mm
  note: mine; keep the shell thin relative to this because normalized bending stiffness
    falls with size (Lin 2011)
- name: tension in the helical pair
  min: 5
  max: 100
  unit: N
  note: mine; equal tension in both hands locks volume and stiffens bending, unequal
    tension rolls the segment in torsion instead
references:
- doi: 10.1242/jeb.056549
  arxiv: null
  title: The diversity of hydrostatic skeletons
  year: 2012
  resolved: true
- doi: 10.1093/icb/icaf106
  arxiv: null
  title: Magic Angles and Force Transmission in Helically Wrapped Worms
  year: 2025
  resolved: true
- doi: 10.1242/jeb.107938
  arxiv: null
  title: Earth worm proportions change as they grow
  year: 2014
  resolved: true
tags:
- stiffen
- lock
- conform
- wrap
confidence: 0.7
status: verified
restricted: false
notes: 'Strongest card of the seed because it needs no fluid: two opposed helical
  tendons, or wound filament lines at about plus and minus 54.7 deg over a soft TPU
  core, form a tendon-actuated stiffness switch that satisfies criterion 2, unlike
  everything else here. Overlap: complements blk_log_spiral, which is the same pressurized
  cylinder but specifies taper and not reinforcement orientation, and it is a fibre-geometry
  alternative to blk_beaded_string jamming. It also gives the library a printed-finger
  rule it lacks, namely that circumferential plus longitudinal reinforcement kinks
  in bending while a crossed helix bends smoothly and resists torsion. No source in
  this seed printed or built it, so criterion 1 rests on a coupon argument. bio_scale_mm
  is my estimate from common annelid segment size; the sources give body mass 0.03
  to 12.89 g and allometric ratios, never millimetres. print_scale_mm chosen so a
  0.8 to 3 mm helix sits resolvably on a finger segment in the same band as the taper
  and log_spiral bricks. No embedded instructions in the fetched text beyond the pipeline
  banner at the head of each file.'
provenance:
  query: hydrostatic skeleton muscle stiffness worm
  seed: s042
  source: openalex
  worker: s042
  batch: 1
---

# Crossed-helical fibre wrap, magic angle

Organism: Annelid hydrostats (Lumbricus terrestris, Nereis virens) and actiniarian column.

Structure. The body wall carries two thin sheets of collagenous connective-tissue fibres wound as opposing right- and left-handed helices around the fluid core, with circular, longitudinal and obliquely striated muscle between them. It is a reinforcement shell, not a muscle, and it does not contract.

Function. It constrains how a pressurized tube may change shape, so the animal can elongate, shorten and bend smoothly while keeping its volume, and it stops the body from twisting or bulging under muscle pressure.

Mechanism. One turn of inextensible helical fibre encloses maximum volume at 54 deg 44 min to the axis, so a wrap close to that angle has little slack and any further length change must stretch stiff fibre or raise pressure, which is what makes the section resist bending. Opposite hands cancel torsion while the helix pitch still changes during elongation, whereas an orthogonal circular-plus-longitudinal wrap resists both length change and bending until it fails by kinking. Off the magic angle the wrap has slack and the section stays compliant, so fibre orientation alone sets the stiffness.

Scale: organism 1 to 10 mm; proposed brick 25 to 90 mm.

References:
- The diversity of hydrostatic skeletons (2012), doi:10.1242/jeb.056549
- Magic Angles and Force Transmission in Helically Wrapped Worms (2025), doi:10.1093/icb/icaf106
- Earth worm proportions change as they grow (2014), doi:10.1242/jeb.107938

Notes. Strongest card of the seed because it needs no fluid: two opposed helical tendons, or wound filament lines at about plus and minus 54.7 deg over a soft TPU core, form a tendon-actuated stiffness switch that satisfies criterion 2, unlike everything else here. Overlap: complements blk_log_spiral, which is the same pressurized cylinder but specifies taper and not reinforcement orientation, and it is a fibre-geometry alternative to blk_beaded_string jamming. It also gives the library a printed-finger rule it lacks, namely that circumferential plus longitudinal reinforcement kinks in bending while a crossed helix bends smoothly and resists torsion. No source in this seed printed or built it, so criterion 1 rests on a coupon argument. bio_scale_mm is my estimate from common annelid segment size; the sources give body mass 0.03 to 12.89 g and allometric ratios, never millimetres. print_scale_mm chosen so a 0.8 to 3 mm helix sits resolvably on a finger segment in the same band as the taper and log_spiral bricks. No embedded instructions in the fetched text beyond the pipeline banner at the head of each file.
