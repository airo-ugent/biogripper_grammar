---
id: blk_pulvinus_differential_thickness_leaf
name: Pulvinus differential-thickness leaf hinge
organism: Leaf pulvini of Fabaceae and Brassicaceae (e.g. Arabidopsis thaliana petiole,
  Mimosa leaflet base)
structure: A pulvinus is a swollen, locally thin-walled joint at the base of a leaflet
  or petiole, split into an upper (extensor) and a lower (flexor) band of large motor
  cells that wrap a central vascular strand. The two bands differ in cell size and
  wall thickness and are separated by a much less extensible middle layer, so the
  joint is a short antagonistic bilayer about a stiff core.
function: It raises and lowers the leaf or leaflet for daily (nyctinastic) and light-tracking
  movements, and in fast species folds the leaf on touch. The movement repositions
  the blade for light capture and sheds mechanical and thermal load without any muscle.
mechanism: Ion pumps change the solute content of the motor cells on one flank, water
  follows osmotically, and that band loses or gains volume while the opposite band
  stays pressurized. Because the two bands sit on either side of a low-extensibility
  middle layer, the volume difference becomes bending strain concentrated in the short
  joint zone, so the whole blade rotates about a localized compliant hinge. Read as
  geometry alone it is an antagonistic bilayer about a shifted neutral axis, which
  a printed unequal-thickness or two-durometer hinge band reproduces directly; only
  the turgor actuation is not reproducible.
bio_scale_mm:
- 0.5
- 8.0
print_scale_mm:
- 12.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- hydraulic
- other
parameters:
- name: hinge_zone_length
  min: 3
  max: 20
  unit: mm
  note: short joint zone the bend concentrates in; proposed print range, not source-extracted
- name: band_thickness_ratio
  min: 1
  max: 4
  unit: ratio
  note: wall thickness of the stiff flank over the compliant flank, the extensor/flexor
    asymmetry
- name: neutral_axis_offset
  min: 20
  max: 50
  unit: '% of hinge thickness'
  note: position of the low-extensibility middle layer
- name: neck_wall_thickness
  min: 0.4
  max: 2.0
  unit: mm
  note: thinnest printable web in TPU 95A / PETG
- name: hinge_included_angle
  min: 15
  max: 90
  unit: deg
  note: petiole/cotyledon elevation range a PALMA-style analyzer tracks
- name: motor_cell_pore_size
  min: 0.5
  max: 3
  unit: mm
  note: optional printed cellular band that stands in for the motor-cell layer and
    tunes bending stiffness; proposed
- name: asymmetry_side
  min: 0
  max: 1
  unit: binary
  note: which flank carries the stiff skin; sets the preferred bend direction
references:
- doi: 10.1186/s13007-016-0153-3
  arxiv: null
  title: 'The plant leaf movement analyzer (PALMA): a simple tool for the analysis
    of periodic cotyledon and leaf movement in Arabidopsis thaliana'
  year: 2017
  resolved: true
- doi: 10.1104/pp.109.3.729
  arxiv: null
  title: Signal Transduction in Leaf Movement
  year: 1995
  resolved: true
- doi: 10.1105/tpc.114.133728
  arxiv: null
  title: Simultaneous Monitoring of Leaf Growth and Leaf Movement
  year: 2014
  resolved: true
tags:
- conform
- wrap
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: nearest existing brick is flexure (registry says biology ''none (compliant-mechanism
  hinge)'', and the brief lists flexure as having no source card); also overlaps blk_venus_flytrap
  / tip_bistable, which is a leaf movement brick but bistable-snapping rather than
  a localized turgor hinge. This card adds the antagonistic-band geometry, not a new
  lock. EVIDENCE LIMIT: none of the three references had an abstract in the hits file
  and none has a pre-fetched text_file, so the mechanism description comes from title
  plus venue only; bio_scale_mm is my own estimate for a pulvinus joint, not a reported
  figure. ACTUATION CAVEAT: the real pulvinus is ionic/osmotic (chemical) and fails
  promotion criterion 2 as an actuator; only the passive structural form is printable,
  which is why confidence is capped at 0.55. No FDM or other print is reported by
  any hit in this seed, hence both evidence lists are empty. No embedded instructions
  encountered (no fetched full text).'
provenance:
  query: leaf hinge plant movement compliant
  seed: s204
  source: crossref
  worker: s204
  batch: 1
---

# Pulvinus differential-thickness leaf hinge

Organism: Leaf pulvini of Fabaceae and Brassicaceae (e.g. Arabidopsis thaliana petiole, Mimosa leaflet base).

Structure. A pulvinus is a swollen, locally thin-walled joint at the base of a leaflet or petiole, split into an upper (extensor) and a lower (flexor) band of large motor cells that wrap a central vascular strand. The two bands differ in cell size and wall thickness and are separated by a much less extensible middle layer, so the joint is a short antagonistic bilayer about a stiff core.

Function. It raises and lowers the leaf or leaflet for daily (nyctinastic) and light-tracking movements, and in fast species folds the leaf on touch. The movement repositions the blade for light capture and sheds mechanical and thermal load without any muscle.

Mechanism. Ion pumps change the solute content of the motor cells on one flank, water follows osmotically, and that band loses or gains volume while the opposite band stays pressurized. Because the two bands sit on either side of a low-extensibility middle layer, the volume difference becomes bending strain concentrated in the short joint zone, so the whole blade rotates about a localized compliant hinge. Read as geometry alone it is an antagonistic bilayer about a shifted neutral axis, which a printed unequal-thickness or two-durometer hinge band reproduces directly; only the turgor actuation is not reproducible.

Scale: organism 0.5 to 8 mm; proposed brick 12 to 60 mm.

References:
- The plant leaf movement analyzer (PALMA): a simple tool for the analysis of periodic cotyledon and leaf movement in Arabidopsis thaliana (2017), doi:10.1186/s13007-016-0153-3
- Signal Transduction in Leaf Movement (1995), doi:10.1104/pp.109.3.729
- Simultaneous Monitoring of Leaf Growth and Leaf Movement (2014), doi:10.1105/tpc.114.133728

Notes. OVERLAP: nearest existing brick is flexure (registry says biology 'none (compliant-mechanism hinge)', and the brief lists flexure as having no source card); also overlaps blk_venus_flytrap / tip_bistable, which is a leaf movement brick but bistable-snapping rather than a localized turgor hinge. This card adds the antagonistic-band geometry, not a new lock. EVIDENCE LIMIT: none of the three references had an abstract in the hits file and none has a pre-fetched text_file, so the mechanism description comes from title plus venue only; bio_scale_mm is my own estimate for a pulvinus joint, not a reported figure. ACTUATION CAVEAT: the real pulvinus is ionic/osmotic (chemical) and fails promotion criterion 2 as an actuator; only the passive structural form is printable, which is why confidence is capped at 0.55. No FDM or other print is reported by any hit in this seed, hence both evidence lists are empty. No embedded instructions encountered (no fetched full text).
