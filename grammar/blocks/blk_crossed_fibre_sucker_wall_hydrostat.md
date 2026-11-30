---
id: blk_crossed_fibre_sucker_wall_hydrostat
name: Crossed-fibre sucker wall hydrostat
organism: Octopoda (Octopus vulgaris and Octopus bimaculoides), sucker wall musculature
structure: The sucker wall is a tightly packed three-dimensional muscle array in three
  orientations, radial fibres traversing the wall, circular fibres around the circumference
  and meridional fibres perpendicular to them, bound by inner and outer fibrous connective
  tissue layers with a mesh of crossed connective tissue fibres embedded in the muscle,
  and sphincter muscles at the orifice.
function: It generates the pressure drop that produces adhesion, returns the sucker
  to its resting shape, and lets the animal hold attachment for long periods at low
  metabolic cost while also bending and elongating the arm that carries the suckers.
mechanism: Radial contraction thins the wall and increases the enclosed volume, and
  because the water inside is cohesive and effectively incompressible that expansion
  puts the water in tension and drops the pressure instead of drawing fluid in. The
  circular and meridional muscles antagonise the radial ones, and the crossed connective
  fibres stretch and store elastic energy that holds the deformed configuration after
  the muscles relax, which is the economical latch; cavitation, the failure of water
  in tension, is the physical ceiling on attachment force, and it lifts with depth
  because ambient pressure rises while the cavitation threshold does not.
bio_scale_mm:
- 2.0
- 40.0
print_scale_mm:
- 25.0
- 50.0
fdm_evidence: []
other_print_evidence:
- Vacuum-driven artificial sucker whose acetabulum and infundibulum pairing reproduces
  the hard-to-soft wall transition, silicone cast from powder-printed moulds, FEA
  on the same geometry at 2.5 mm mesh, Sareh 2017
actuation:
- tendon
- hydraulic
- pneumatic
- passive
parameters:
- name: fibre orientations in wall
  min: 3
  max: 3
  unit: count
  note: radial, circular, meridional (Kier 2002)
- name: meridional-to-circular fibre angle
  min: 90
  max: 90
  unit: deg
  note: orientations are perpendicular to each other (Kier 2002)
- name: wall thinning strain under radial contraction
  min: null
  max: null
  unit: fraction
  note: wall thins and cavity volume grows; no number reported
- name: pressure drop generated
  min: 0.1
  max: 0.268
  unit: MPa
  note: below ambient (Tramacere 2013, 2014)
- name: printed TPU wall thickness
  min: 1
  max: 3
  unit: mm
  note: proposed for a tendon-thinned sealed chamber
- name: crossed-fibre mesh areal fraction
  min: null
  max: null
  unit: fraction
  note: energy-storing crossed fibre mesh described, density not measured; printable
    as an internal diagonal lattice
- name: chamber diameter
  min: 25
  max: 50
  unit: mm
  note: proposed brick size, anchored to the 2-40 mm sucker range (Tramacere 2014)
references:
- doi: 10.1093/icb/42.6.1146
  arxiv: null
  title: The Structure and Adhesive Mechanism of Octopus Suckers
  year: 2002
  resolved: true
- doi: 10.1371/journal.pone.0065074
  arxiv: null
  title: The Morphology and Adhesion Mechanism of Octopus vulgaris Suckers
  year: 2013
  resolved: true
- doi: 10.1098/rsif.2017.0395
  arxiv: null
  title: 'Anchoring like octopus: biologically inspired soft artificial sucker'
  year: 2017
  resolved: true
- doi: 10.1002/aisy.201900154
  arxiv: null
  title: New Insights on the Control and Function of Octopus Suckers
  year: 2020
  resolved: true
tags:
- adhere
- stiffen
- lock
- conform
- grasp
confidence: 0.45
status: verified
restricted: false
notes: 'Overlaps blk_octopus_helical_muscle_tunic and blk_log_spiral on the muscular-hydrostat
  side and blk_octopus_sucker_doming_adhesion_pad on the actuation side; the new content
  for a brick is the crossed connective-fibre mesh as an elastic latch that holds
  a deformed sealed chamber after the actuator relaxes, a stiffness-switching idea
  transferable to a tendon-loaded printed lattice, plus the explicit cavitation limit
  that says how much load a fluid-tension pad can ever carry. Brick form: a sealed
  TPU chamber with a PETG end ring, a tendon that thins the wall, and an internal
  crossed lattice that stores the return energy; the host jaw closes the seal. Doubt:
  the tensioned-water principle is the hardest part to reproduce in air, where a printed
  chamber would simply pull air past the seal, so this card is strongest as the tendon-lattice
  stiffness mechanism rather than as an adhesive pad.'
provenance:
  query: octopus sucker infundibulum structure
  seed: b033
  source: openalex
  worker: b033
  batch: 3
---

# Crossed-fibre sucker wall hydrostat

Organism: Octopoda (Octopus vulgaris and Octopus bimaculoides), sucker wall musculature.

Structure. The sucker wall is a tightly packed three-dimensional muscle array in three orientations, radial fibres traversing the wall, circular fibres around the circumference and meridional fibres perpendicular to them, bound by inner and outer fibrous connective tissue layers with a mesh of crossed connective tissue fibres embedded in the muscle, and sphincter muscles at the orifice.

Function. It generates the pressure drop that produces adhesion, returns the sucker to its resting shape, and lets the animal hold attachment for long periods at low metabolic cost while also bending and elongating the arm that carries the suckers.

Mechanism. Radial contraction thins the wall and increases the enclosed volume, and because the water inside is cohesive and effectively incompressible that expansion puts the water in tension and drops the pressure instead of drawing fluid in. The circular and meridional muscles antagonise the radial ones, and the crossed connective fibres stretch and store elastic energy that holds the deformed configuration after the muscles relax, which is the economical latch; cavitation, the failure of water in tension, is the physical ceiling on attachment force, and it lifts with depth because ambient pressure rises while the cavitation threshold does not.

Scale: organism 2 to 40 mm; proposed brick 25 to 50 mm.

Other print evidence (not FDM):
- Vacuum-driven artificial sucker whose acetabulum and infundibulum pairing reproduces the hard-to-soft wall transition, silicone cast from powder-printed moulds, FEA on the same geometry at 2.5 mm mesh, Sareh 2017

References:
- The Structure and Adhesive Mechanism of Octopus Suckers (2002), doi:10.1093/icb/42.6.1146
- The Morphology and Adhesion Mechanism of Octopus vulgaris Suckers (2013), doi:10.1371/journal.pone.0065074
- Anchoring like octopus: biologically inspired soft artificial sucker (2017), doi:10.1098/rsif.2017.0395
- New Insights on the Control and Function of Octopus Suckers (2020), doi:10.1002/aisy.201900154

Notes. Overlaps blk_octopus_helical_muscle_tunic and blk_log_spiral on the muscular-hydrostat side and blk_octopus_sucker_doming_adhesion_pad on the actuation side; the new content for a brick is the crossed connective-fibre mesh as an elastic latch that holds a deformed sealed chamber after the actuator relaxes, a stiffness-switching idea transferable to a tendon-loaded printed lattice, plus the explicit cavitation limit that says how much load a fluid-tension pad can ever carry. Brick form: a sealed TPU chamber with a PETG end ring, a tendon that thins the wall, and an internal crossed lattice that stores the return energy; the host jaw closes the seal. Doubt: the tensioned-water principle is the hardest part to reproduce in air, where a printed chamber would simply pull air past the seal, so this card is strongest as the tendon-lattice stiffness mechanism rather than as an adhesive pad.
