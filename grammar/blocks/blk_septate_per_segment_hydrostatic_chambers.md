---
id: blk_septate_per_segment_hydrostatic_chambers
name: Septate per-segment hydrostatic chambers
organism: Lumbricus terrestris and other segmented annelids
structure: Muscular transverse septa divide the coelom into a chain of sealed fluid-filled
  chambers, each ringed by circular muscle, lined by longitudinal muscle and carrying
  its own setae, so no fluid passes between neighbours during normal locomotion.
function: It lets each segment be deformed and held on its own, producing peristaltic
  waves, localized bending, and the ability to push hard sideways against a burrow
  wall without squeezing the rest of the animal.
mechanism: Each chamber is an independent constant-volume hydrostat, so circular contraction
  there elongates that segment only, with the septa supplying the antagonism a rigid
  joint would otherwise supply. Because the trapped volume cannot escape along the
  body, the pressure set in one chamber fixes that chamber's bending stiffness while
  its neighbours stay soft. Partitioning therefore converts one global pressure source
  into per-segment localized stiffness.
bio_scale_mm:
- 1.0
- 8.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- hydraulic
- pneumatic
- tendon
- passive
parameters:
- name: chambers per 100 mm of chain
  min: 2
  max: 8
  unit: count
  note: mine; roughly one septate chamber per body diameter, each behaving as one
    joint
- name: chamber length-to-diameter ratio
  min: 0.3
  max: 1.5
  unit: ratio
  note: Kier 2012 dr/dl = -r/2l means elongate chambers give more extension per unit
    diameter change; Kurth and Kier 2014 measured the ratio rising 117 to 163 percent
    with growth
- name: septum wall thickness
  min: 0.8
  max: 3.0
  unit: mm
  note: mine; must print as a monolithic internal wall, so not thinner than about
    two perimeters
- name: body-wall thickness ratio t over r
  min: 0.05
  max: 0.3
  unit: ratio
  note: Kier 2012 thin-walled cylinder of radius r and wall t gives longitudinal stress
    pr/2t and circumferential stress pr/t, so circumferential load is twice axial
- name: per-chamber overpressure
  min: null
  max: null
  unit: kPa
  note: no value in these sources; Dorgan 2010 reports only that earthworm pressure
    is higher while burrowing than crawling. A 10 to 100 kPa coupon sweep is my suggestion
- name: chamber diameter
  min: 8
  max: 30
  unit: mm
  note: mine
- name: axial bore for a coupling tendon
  min: 1.5
  max: 6.0
  unit: mm
  note: mine; the fluid-free way to run antagonism through the sealed chain, routing
    alongside the existing route brick
- name: gearing gradient base to tip
  min: 1.0
  max: 2.0
  unit: ratio
  note: Po 2024 found a proximal to distal gearing gradient in a chain of hydraulic
    units, force-biased proximally and displacement-biased distally; Kurth and Kier
    2014 found front and rear proportions change differently. Numbers mine
references:
- doi: 10.1242/jeb.056549
  arxiv: null
  title: The diversity of hydrostatic skeletons
  year: 2012
  resolved: true
- doi: 10.1242/jeb.098137
  arxiv: null
  title: Scaling of the hydrostatic skeleton in the earthworm Lumbricus terrestris
  year: 2014
  resolved: true
- doi: 10.1007/s11340-010-9399-2
  arxiv: null
  title: Environmental Constraints on the Mechanics of Crawling and Burrowing Using
    Hydrostatic Skeletons
  year: 2010
  resolved: true
- doi: 10.1242/jeb.247804
  arxiv: null
  title: 'Gearing in a hydrostatic skeleton: the tube feet of juvenile sea stars (Leptasterias
    sp.)'
  year: 2024
  resolved: true
tags:
- stiffen
- wrap
- conform
- grasp
confidence: 0.55
status: verified
restricted: false
notes: 'Overlap: blk_log_spiral is a continuous muscular hydrostat with no internal
  partitions, so this card contributes the compartment as the unit of independent
  stiffness, and blk_beaded_string locks a whole chain at once rather than per compartment.
  The pressure route conflicts with criterion 2, so the promotable form is the geometry
  alone, printed internal walls plus one tendon through the bore stiffened by antagonistic
  co-contraction; sealed fluid chambers stay on the record for the curator to waive.
  bio_scale_mm is my estimate, the sources give mass range and length-to-diameter
  change only. print_scale_mm per chamber gives 3 to 5 chambers in a 60 to 150 mm
  finger. No print evidence in this seed.'
provenance:
  query: hydrostatic skeleton muscle stiffness worm
  seed: s042
  source: openalex
  worker: s042
  batch: 1
---

# Septate per-segment hydrostatic chambers

Organism: Lumbricus terrestris and other segmented annelids.

Structure. Muscular transverse septa divide the coelom into a chain of sealed fluid-filled chambers, each ringed by circular muscle, lined by longitudinal muscle and carrying its own setae, so no fluid passes between neighbours during normal locomotion.

Function. It lets each segment be deformed and held on its own, producing peristaltic waves, localized bending, and the ability to push hard sideways against a burrow wall without squeezing the rest of the animal.

Mechanism. Each chamber is an independent constant-volume hydrostat, so circular contraction there elongates that segment only, with the septa supplying the antagonism a rigid joint would otherwise supply. Because the trapped volume cannot escape along the body, the pressure set in one chamber fixes that chamber's bending stiffness while its neighbours stay soft. Partitioning therefore converts one global pressure source into per-segment localized stiffness.

Scale: organism 1 to 8 mm; proposed brick 15 to 45 mm.

References:
- The diversity of hydrostatic skeletons (2012), doi:10.1242/jeb.056549
- Scaling of the hydrostatic skeleton in the earthworm Lumbricus terrestris (2014), doi:10.1242/jeb.098137
- Environmental Constraints on the Mechanics of Crawling and Burrowing Using Hydrostatic Skeletons (2010), doi:10.1007/s11340-010-9399-2
- Gearing in a hydrostatic skeleton: the tube feet of juvenile sea stars (Leptasterias sp.) (2024), doi:10.1242/jeb.247804

Notes. Overlap: blk_log_spiral is a continuous muscular hydrostat with no internal partitions, so this card contributes the compartment as the unit of independent stiffness, and blk_beaded_string locks a whole chain at once rather than per compartment. The pressure route conflicts with criterion 2, so the promotable form is the geometry alone, printed internal walls plus one tendon through the bore stiffened by antagonistic co-contraction; sealed fluid chambers stay on the record for the curator to waive. bio_scale_mm is my estimate, the sources give mass range and length-to-diameter change only. print_scale_mm per chamber gives 3 to 5 chambers in a 60 to 150 mm finger. No print evidence in this seed.
