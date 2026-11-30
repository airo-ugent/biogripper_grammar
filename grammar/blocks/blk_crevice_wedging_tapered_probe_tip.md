---
id: blk_crevice_wedging_tapered_probe_tip
name: Crevice-wedging tapered probe tip
organism: Lumbricus terrestris (common earthworm); Thoracophelia mucronata
structure: A tapered, fluid-filled anterior end that can be swollen segment by segment,
  entering an existing crack on a blunt conical nose and then bearing sideways with
  the next few segments. In the sand burrower this same zone carries the separately
  sealable head chamber and the two sideways ridges.
function: It pries a passage open instead of digging one, so the animal can follow
  a crack whose width is far less than its own body diameter, and it can change direction
  by choosing which side of the crack to load.
mechanism: 'Axial push on the cone converts into radial splitting force at the faces,
  and a local radial expansion immediately behind the nose holds the crack open while
  the next segment arrives. Axial elongation force against a dead end (0.26·mb^0.47
  N) and radial push (0.32·mb^0.43 N) are comparable, so the worm pushes sideways
  about as hard as it pushes forward and a tip designed only for axial thrust wastes
  half its capability. The medium sets whether this works at all: in elastic muds
  the burrow extends by fracture, in sand grains have to be displaced one by one,
  and compaction alone cut burrowing from 13.5 to 5.8 cm/day for A. caliginosa and
  6.5 to 3.6 cm/day for A. longa, at about 50% more energy cost, so a printed probe
  should carry a wedge for opening and an anchor for recovery rather than relying
  on the wedge alone.'
bio_scale_mm:
- 4.0
- 15.0
print_scale_mm:
- 10.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: nose half-angle
  min: 6
  max: 18
  unit: deg
  note: proposed; below about 8 deg the wedge is fragile in FDM, above about 18 deg
    the faces skid instead of splitting
- name: nose length
  min: 8
  max: 30
  unit: mm
  note: proposed, set by the gap the probe has to enter
- name: fluke span
  min: 12
  max: 40
  unit: mm
  note: proposed, the widened shoulder behind the nose that holds the crack open
- name: fluke thickness
  min: 1.5
  max: 4
  unit: mm
  note: proposed, TPU for a compliant fluke, PETG or PLA for a splitting one
- name: tip radius
  min: 0.5
  max: 3
  unit: mm
  note: proposed; a rounded tip resists catching and lets the fluke do the work
- name: shank diameter
  min: 5
  max: 12
  unit: mm
  note: proposed; slender enough for a gap, thick enough to avoid buckling in a 60
    mm cantilever
- name: peak splitting force (bio)
  min: 0.05
  max: 0.9
  unit: N
  note: radial force 0.32·mb^0.43 N for mb 0.012-8.9 g (Quillin 2000); a printed PETG
    wedge exceeds this by an order of magnitude
references:
- doi: 10.1242/jeb.203.18.2757
  arxiv: null
  title: Ontogenetic Scaling of Burrowing Forces in the Earthworm Lumbricus Terrestris
  year: 2000
  resolved: true
- doi: 10.1007/s11340-010-9399-2
  arxiv: null
  title: Environmental Constraints on the Mechanics of Crawling and Burrowing Using
    Hydrostatic Skeletons
  year: 2010
  resolved: true
- doi: 10.54612/a.5fhh1r6sg4
  arxiv: null
  title: Effects of soil compaction on burrowing and energy costs of different earthworm
    species
  year: 2023
  resolved: true
- doi: 10.1242/jeb.167759
  arxiv: null
  title: Kinematics of burrowing by peristalsis in granular sands
  year: 2018
  resolved: true
tags:
- reach
- capture
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap to declare: the existing taper brick (blk_log_spiral / the taper chain
  brick) already carries the idea of a slendering appendage, and this card adds to
  it the wedge geometry, the measured fact that sideways and forward forces are comparable,
  and the substrate window, so a curator could reasonably merge it into taper as extra
  parameters rather than promote a fifth tip shape. No source printed a wedging probe
  tip, so both evidence lists are empty and criterion 1 rests on the mechanical argument
  in the parameters note: 60 mm of 3 mm-wall PETG on a 10 mm shank carries several
  newtons axially before buckling, and the biological force it imitates is under 1
  N, which is the strongest printability case in this seed. ''capture'' and ''clean''
  tag the intended use (pry a gap open behind a fixed edge and drag dislodged debris
  back out), which is my proposal, not a source claim. Dorgan 2010 is the better citation
  for the fracture-versus-grain-displacement distinction and is a stiffness-neutral
  review; it belongs to seed s042''s hit list, not this seed''s.'
provenance:
  query: earthworm burrowing peristalsis
  seed: s137
  source: crossref
  worker: s137
  batch: 1
---

# Crevice-wedging tapered probe tip

Organism: Lumbricus terrestris (common earthworm); Thoracophelia mucronata.

Structure. A tapered, fluid-filled anterior end that can be swollen segment by segment, entering an existing crack on a blunt conical nose and then bearing sideways with the next few segments. In the sand burrower this same zone carries the separately sealable head chamber and the two sideways ridges.

Function. It pries a passage open instead of digging one, so the animal can follow a crack whose width is far less than its own body diameter, and it can change direction by choosing which side of the crack to load.

Mechanism. Axial push on the cone converts into radial splitting force at the faces, and a local radial expansion immediately behind the nose holds the crack open while the next segment arrives. Axial elongation force against a dead end (0.26·mb^0.47 N) and radial push (0.32·mb^0.43 N) are comparable, so the worm pushes sideways about as hard as it pushes forward and a tip designed only for axial thrust wastes half its capability. The medium sets whether this works at all: in elastic muds the burrow extends by fracture, in sand grains have to be displaced one by one, and compaction alone cut burrowing from 13.5 to 5.8 cm/day for A. caliginosa and 6.5 to 3.6 cm/day for A. longa, at about 50% more energy cost, so a printed probe should carry a wedge for opening and an anchor for recovery rather than relying on the wedge alone.

Scale: organism 4 to 15 mm; proposed brick 10 to 60 mm.

References:
- Ontogenetic Scaling of Burrowing Forces in the Earthworm Lumbricus Terrestris (2000), doi:10.1242/jeb.203.18.2757
- Environmental Constraints on the Mechanics of Crawling and Burrowing Using Hydrostatic Skeletons (2010), doi:10.1007/s11340-010-9399-2
- Effects of soil compaction on burrowing and energy costs of different earthworm species (2023), doi:10.54612/a.5fhh1r6sg4
- Kinematics of burrowing by peristalsis in granular sands (2018), doi:10.1242/jeb.167759

Notes. Overlap to declare: the existing taper brick (blk_log_spiral / the taper chain brick) already carries the idea of a slendering appendage, and this card adds to it the wedge geometry, the measured fact that sideways and forward forces are comparable, and the substrate window, so a curator could reasonably merge it into taper as extra parameters rather than promote a fifth tip shape. No source printed a wedging probe tip, so both evidence lists are empty and criterion 1 rests on the mechanical argument in the parameters note: 60 mm of 3 mm-wall PETG on a 10 mm shank carries several newtons axially before buckling, and the biological force it imitates is under 1 N, which is the strongest printability case in this seed. 'capture' and 'clean' tag the intended use (pry a gap open behind a fixed edge and drag dislodged debris back out), which is my proposal, not a source claim. Dorgan 2010 is the better citation for the fracture-versus-grain-displacement distinction and is a stiffness-neutral review; it belongs to seed s042's hit list, not this seed's.
