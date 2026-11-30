---
id: blk_pressurized_thin_shell_incompressible
name: Pressurized thin shell, incompressible core
organism: Manduca sexta (tobacco hornworm) larva
structure: A thin, anisotropic, non-linear cuticle shell filled with soft muscle and
  nearly incompressible fluid, with circular and longitudinal muscle layers in the
  wall; body density and baseline pressure stay almost constant while mass rises ten
  thousand fold in two weeks.
function: It props the larva up as a bendable beam that its own muscles can still
  shape, so locomotion kinematics barely change across a huge growth range.
mechanism: Raising internal pressure increases bending stiffness non-linearly, because
  the shell can change shape only by stretching or by compressing a fluid that will
  not compress, and wall muscle activation roughly doubles that stiffness inside the
  physiological pressure band. The wall carries tension and the core carries volume
  only. Normalized bending stiffness falls as size grows, and merely thickening the
  cuticle or adding muscle area reduces structural stiffness rather than raising it.
bio_scale_mm:
- 2.0
- 12.0
print_scale_mm:
- 20.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- hydraulic
- pneumatic
- tendon
- passive
parameters:
- name: activated to inactive bending-stiffness ratio
  min: 1
  max: 2
  unit: ratio
  note: 'Lin 2011: muscle activation can double the bending stiffness of the hydrostatic
    skeleton in the physiological pressure range'
- name: shell thickness to core radius t over r
  min: 0.05
  max: 0.3
  unit: ratio
  note: mine, bounded by the thin-wall analysis in Kier 2012 on which this mechanism
    depends
- name: shell wall thickness
  min: 0.2
  max: 3.0
  unit: mm
  note: mine; thin so it takes tension only, as the caterpillar cuticle does in a
    hydrostat
- name: internal overpressure
  min: null
  max: null
  unit: kPa
  note: Lin 2011 measured baseline body pressure but the abstract gives no value,
    so I supply no range
- name: length-to-diameter ratio as size proxy
  min: 1
  max: 8
  unit: ratio
  note: 'Lin 2011: increasing body size decreases normalized bending stiffness, so
    the same wall fraction stiffens a small brick far more than a large one'
- name: incompressible core fill fraction
  min: 0.6
  max: 1.0
  unit: ratio
  note: mine; below about 0.6 the core itself compresses and the pressure to stiffness
    coupling weakens
- name: target stiffness range of the brick
  min: 10000
  max: 10000
  unit: ratio
  note: 'ambition, not achievement: molting blue crab cuticle changes flexural stiffness
    about four orders of magnitude between soft-shell and hard-shell stages (Taylor
    2007), but by mineralizing the material'
- name: core diameter
  min: 8
  max: 40
  unit: mm
  note: mine
references:
- doi: 10.1242/jeb.051029
  arxiv: null
  title: Scaling of caterpillar body properties and its biomechanical implications
    for the use of a hydrostatic skeleton
  year: 2011
  resolved: true
- doi: 10.1242/jeb.056549
  arxiv: null
  title: The diversity of hydrostatic skeletons
  year: 2012
  resolved: true
- doi: 10.1242/jeb.007054
  arxiv: null
  title: Mechanical properties of the rigid and hydrostatic skeletons of molting blue
    crabs, Callinectes sapidus Rathbun
  year: 2007
  resolved: true
tags:
- stiffen
- conform
confidence: 0.5
status: verified
restricted: false
notes: 'The value here is two scaling rules rather than a new brick shape: pressure
  stiffens non-linearly, and normalized bending stiffness drops with size, so a 150
  mm printed finger cannot copy a worm by wall fraction alone and needs reinforcement
  geometry, which is the first card of this seed. Overlap: no existing brick is a
  pressure-stiffened shell, nearest is blk_log_spiral. The crab molt paper is kept
  as a range benchmark and a caution only, because its switch is cuticle mineralization
  over days and is not printable, so it is not proposed as a card of its own. bio_scale_mm
  is my estimate of larval body diameter, sources give milligram to gram masses. print_scale_mm
  for a shelled segment. Actuation recorded truthfully as pressure-based even though
  criterion 2 blocks it, the tendon analogue being the helical wrap card.'
provenance:
  query: hydrostatic skeleton muscle stiffness worm
  seed: s042
  source: openalex
  worker: s042
  batch: 1
---

# Pressurized thin shell, incompressible core

Organism: Manduca sexta (tobacco hornworm) larva.

Structure. A thin, anisotropic, non-linear cuticle shell filled with soft muscle and nearly incompressible fluid, with circular and longitudinal muscle layers in the wall; body density and baseline pressure stay almost constant while mass rises ten thousand fold in two weeks.

Function. It props the larva up as a bendable beam that its own muscles can still shape, so locomotion kinematics barely change across a huge growth range.

Mechanism. Raising internal pressure increases bending stiffness non-linearly, because the shell can change shape only by stretching or by compressing a fluid that will not compress, and wall muscle activation roughly doubles that stiffness inside the physiological pressure band. The wall carries tension and the core carries volume only. Normalized bending stiffness falls as size grows, and merely thickening the cuticle or adding muscle area reduces structural stiffness rather than raising it.

Scale: organism 2 to 12 mm; proposed brick 20 to 80 mm.

References:
- Scaling of caterpillar body properties and its biomechanical implications for the use of a hydrostatic skeleton (2011), doi:10.1242/jeb.051029
- The diversity of hydrostatic skeletons (2012), doi:10.1242/jeb.056549
- Mechanical properties of the rigid and hydrostatic skeletons of molting blue crabs, Callinectes sapidus Rathbun (2007), doi:10.1242/jeb.007054

Notes. The value here is two scaling rules rather than a new brick shape: pressure stiffens non-linearly, and normalized bending stiffness drops with size, so a 150 mm printed finger cannot copy a worm by wall fraction alone and needs reinforcement geometry, which is the first card of this seed. Overlap: no existing brick is a pressure-stiffened shell, nearest is blk_log_spiral. The crab molt paper is kept as a range benchmark and a caution only, because its switch is cuticle mineralization over days and is not printable, so it is not proposed as a card of its own. bio_scale_mm is my estimate of larval body diameter, sources give milligram to gram masses. print_scale_mm for a shelled segment. Actuation recorded truthfully as pressure-based even though criterion 2 blocks it, the tendon analogue being the helical wrap card.
