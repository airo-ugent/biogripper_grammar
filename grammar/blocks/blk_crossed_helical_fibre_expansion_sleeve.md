---
id: blk_crossed_helical_fibre_expansion_sleeve
name: Crossed-helical fibre expansion sleeve
organism: Annelida (earthworm body wall);helically wrapped pressurised cylinders generally
structure: The body wall wraps the fluid cavity with crossed helical layers of nearly
  inextensible fibres, and the wrap angle relative to the axis decides which dimension
  changes when the animal contracts. The same crossed-helical wrapping appears in
  tentacles, trunks, tube feet and notochords.
function: 'It is the transmission of a hydrostatic skeleton, letting one muscle set
  produce both antagonism and stiffness: circular muscle becomes a radial bulge, longitudinal
  muscle becomes shortening, and the wrap stores energy that resists bending.'
mechanism: 'A pressurised cylinder carries a hoop stress twice the longitudinal stress,
  and a crossed-helical wrap holds both only at the magic angle of about 54.7 deg.
  Away from that angle a constant-volume cylinder must stretch its fibres, so it changes
  shape and delivers an external axial or radial force, and the angle sets the split
  between force advantage and displacement advantage. Translated to a fluid-free brick:
  a sleeve printed with two crossed sets of helical ribs over a compliant core narrows
  when the ribs are pulled into tension and bulges when they are released and the
  core pushes out, so one tendon per direction gives the thin-sliding and fat-anchoring
  phases of the worm gait without any pressure line.'
bio_scale_mm:
- 4.0
- 12.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: fibre angle
  min: 45
  max: 65
  unit: deg to axis
  note: 54.7 deg is the magic angle where a pressurised cylinder neither lengthens
    nor bulges (Ellers 2025); sweeping across it flips axial output for radial output
- name: helical layers
  min: 1
  max: 2
  unit: count
  note: two crossed layers are needed to carry both hoop and longitudinal stress;
    one layer twists as it deforms
- name: ribs per layer
  min: 8
  max: 24
  unit: count
  note: proposed; more ribs give a smoother bore and a smaller diameter change per
    stroke
- name: rib cross-section
  min: 1
  max: 3
  unit: mm
  note: proposed; must be printable as a continuous spiral wall, not as islands
- name: sleeve length
  min: 20
  max: 60
  unit: mm
  note: proposed; short bulge zones buy radial mechanical advantage, per the longer-thinner
    adult worm (Kurth & Kier 2014)
- name: sleeve outer diameter
  min: 15
  max: 40
  unit: mm
  note: proposed to match the probe of card 1 and the bore of card 3
- name: axial stroke
  min: 15
  max: 45
  unit: '% of sleeve length'
  note: range used with a printed bristled skin (Tirado 2024), above which durability
    fell off
- name: core compression
  min: 10
  max: 40
  unit: '%'
  note: proposed; the compliant core is what turns the sleeve's contraction into a
    bulge when the tendon is released
references:
- doi: 10.1093/icb/icaf106
  arxiv: null
  title: Magic Angles and Force Transmission in Helically Wrapped Worms
  year: 2025
  resolved: true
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
- doi: 10.1242/jeb.167759
  arxiv: null
  title: Kinematics of burrowing by peristalsis in granular sands
  year: 2018
  resolved: true
- doi: 10.1002/advs.202400012
  arxiv: null
  title: Earthworm-Inspired Soft Skin Crawling Robot
  year: 2024
  resolved: true
tags:
- reach
- lock
- stiffen
confidence: 0.5
status: verified
restricted: false
notes: 'This card is the enabling transmission for cards 1 and 3 and is the weakest
  evidence case in the seed: no source printed a crossed-helical rib sleeve, no source
  printed any of these, and the angle arithmetic is taken from a modelling paper on
  worm bodies rather than from a robot, so the flag is low on purpose. If the curator
  prefers fewer bricks, fold the fibre-angle knob into the tendon-driven chain card
  and drop this one. It overlaps the stiffness-switching class (fibre and layer jamming
  seeds) and the route brick for tendon paths: what it adds is a single geometric
  knob that converts an axial tendon pull into a diameter change, which no existing
  brick provides. Real FDM risk named honestly: interlayer shear, since the rib must
  be printed as one continuous spiral wall or the crossing behaves as two independent
  bands, and the core-sleeve interference needs a printed clearance of at least 0.4
  mm. bio_scale_mm again estimated from an adult body diameter of about 6-8 mm (Quillin''s
  8.9 g), not reported by the sources.'
provenance:
  query: earthworm burrowing peristalsis
  seed: s137
  source: crossref
  worker: s137
  batch: 1
---

# Crossed-helical fibre expansion sleeve

Organism: Annelida (earthworm body wall);helically wrapped pressurised cylinders generally.

Structure. The body wall wraps the fluid cavity with crossed helical layers of nearly inextensible fibres, and the wrap angle relative to the axis decides which dimension changes when the animal contracts. The same crossed-helical wrapping appears in tentacles, trunks, tube feet and notochords.

Function. It is the transmission of a hydrostatic skeleton, letting one muscle set produce both antagonism and stiffness: circular muscle becomes a radial bulge, longitudinal muscle becomes shortening, and the wrap stores energy that resists bending.

Mechanism. A pressurised cylinder carries a hoop stress twice the longitudinal stress, and a crossed-helical wrap holds both only at the magic angle of about 54.7 deg. Away from that angle a constant-volume cylinder must stretch its fibres, so it changes shape and delivers an external axial or radial force, and the angle sets the split between force advantage and displacement advantage. Translated to a fluid-free brick: a sleeve printed with two crossed sets of helical ribs over a compliant core narrows when the ribs are pulled into tension and bulges when they are released and the core pushes out, so one tendon per direction gives the thin-sliding and fat-anchoring phases of the worm gait without any pressure line.

Scale: organism 4 to 12 mm; proposed brick 15 to 60 mm.

References:
- Magic Angles and Force Transmission in Helically Wrapped Worms (2025), doi:10.1093/icb/icaf106
- The diversity of hydrostatic skeletons (2012), doi:10.1242/jeb.056549
- Scaling of the hydrostatic skeleton in the earthworm Lumbricus terrestris (2014), doi:10.1242/jeb.098137
- Kinematics of burrowing by peristalsis in granular sands (2018), doi:10.1242/jeb.167759
- Earthworm-Inspired Soft Skin Crawling Robot (2024), doi:10.1002/advs.202400012

Notes. This card is the enabling transmission for cards 1 and 3 and is the weakest evidence case in the seed: no source printed a crossed-helical rib sleeve, no source printed any of these, and the angle arithmetic is taken from a modelling paper on worm bodies rather than from a robot, so the flag is low on purpose. If the curator prefers fewer bricks, fold the fibre-angle knob into the tendon-driven chain card and drop this one. It overlaps the stiffness-switching class (fibre and layer jamming seeds) and the route brick for tendon paths: what it adds is a single geometric knob that converts an axial tendon pull into a diameter change, which no existing brick provides. Real FDM risk named honestly: interlayer shear, since the rib must be printed as one continuous spiral wall or the crossing behaves as two independent bands, and the core-sleeve interference needs a printed clearance of at least 0.4 mm. bio_scale_mm again estimated from an adult body diameter of about 6-8 mm (Quillin's 8.9 g), not reported by the sources.
