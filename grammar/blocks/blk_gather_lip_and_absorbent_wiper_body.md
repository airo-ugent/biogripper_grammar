---
id: blk_gather_lip_and_absorbent_wiper_body
name: Gather lip and absorbent wiper body
organism: None reported (the wiper tool of a mobile manipulator; the source models
  the debris, not an animal)
structure: 'A wiping face doing two different jobs: a straight thin leading edge that
  bears on the surface and displaces dry particles, backed by a compliant body that
  takes liquid into itself. In the model the state of each particle is either on the
  table or on the wiper, and one uptake coefficient switches between the two behaviours.'
function: One stroke either sweeps crumbs into a line or soaks up a spill, and the
  operational fact the paper states plainly is that a wiper cannot capture crumbs
  at all - they are gathered first and then removed by another method, a vacuum or
  being pushed into a bin. A planning constraint is added because wiping must keep
  the debris on the table rather than carry it off.
mechanism: Uptake is a Poisson process acting only on particles that are simultaneously
  on the table and under the wiper, so liquid removal scales with contact area and
  dwell, while dry particles are simulated with zero uptake and are merely displaced
  by the strip the face sweeps. Sticking liquids (honey is named) sit between those
  two regimes, which is why one geometry cannot do both jobs. Reading it as a brick,
  the gather function wants a stiff straight edge aligned to the stroke and the absorb
  function wants thickness and void volume behind it, and the same straight edge is
  what drags debris out of a gap.
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 50.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- servo
parameters:
- name: gather lip thickness
  min: 1
  max: 3
  unit: mm
  note: proposed; a thin straight PETG or PLA edge that keeps dry particles on the
    table, printable as the hard half of a two-material tip
- name: lip rake angle to the surface
  min: 0
  max: 25
  unit: deg
  note: proposed; 0 deg is a flat squeegee scrape, larger angles let the edge ride
    over debris instead of pushing it
- name: absorbent body thickness
  min: 5
  max: 25
  unit: mm
  note: proposed; liquid held per stroke scales with the void volume behind the lip
- name: body void fraction (open-cell lattice)
  min: 50
  max: 90
  unit: '%'
  note: proposed; no source here measured uptake by a printed lattice, and a fabric
    or foam pad will beat one
- name: uptake rate coefficient (the Poisson intensity)
  min: null
  max: null
  unit: 1/s
  note: the single knob separating the push regime from the absorb regime in the model;
    its value was stripped with the equations, and the paper notes only that increasing
    it moves the simulation from pushed spill to partially absorbed spill
- name: swept strip width (face width)
  min: 20
  max: 100
  unit: mm
  note: proposed; the model advances a wipe as a start position, a direction and a
    length, so coverage per pass is the face width times the stroke
- name: wipe stroke length
  min: 50
  max: 300
  unit: mm
  note: proposed; the source bounds the action space in symbols that the extraction
    removed
- name: face alignment to the surface
  min: 0
  max: 5
  unit: deg
  note: the framework converts each planned segment to a wiping pose by aligning the
    wipe with the pose of the table, so the lip must track the surface plane
references:
- doi: null
  arxiv: '2210.10865'
  title: Robotic Table Wiping via Reinforcement Learning and Whole-body Trajectory
    Optimization
  year: 2022
  resolved: true
- doi: null
  arxiv: '2006.09107'
  title: Learning from Demonstration with Weakly Supervised Disentanglement
  year: 2020
  resolved: true
tags:
- wipe
- clean
- capture
- conform
- reach
confidence: 0.65
status: verified
restricted: false
notes: 'No organism, hence bio_scale_mm 0 by the library convention. OVERLAP: the
  absorbent half duplicates blk_sponge_tool_sheath_on_tapered_probe and the foam-core
  pad cards (Human palmar pad with foam core, blk_pad_plain), and the straight edge
  duplicates blk_damselfly_seta_backed_squeegee_lamina and tip_nail_scoop. What is
  new and worth keeping is the functional split stated from robot evidence rather
  than from biology: a wiper cannot capture dry debris, so a library needs a gather
  brick and an absorb brick, not one wet-wipe brick; and the constraint that the tool
  must not carry debris out of the cleaned region, which argues for an edge that leaves
  material behind it in a line. A PR2 sponge task (arXiv:2006.09107) independently
  names the two primitive motions, forcefully pressing a sponge and moving it along
  a surface. SCALE CHOICE: 50-140 mm is my proposal for a two-material tip that carries
  a 1-3 mm lip and 5-25 mm of void behind it; no source reports a printed wiper. CAVEATS:
  both evidence lists are empty on purpose - no source in this seed printed anything,
  and I will not infer a process. The liquid-uptake numbers were stripped with the
  equations, and printed TPU lattices are likely to hold far less than the fabric
  or sponge the sources actually used, so confidence is moderate.'
provenance:
  query: wiping table
  seed: c006
  source: arxiv
  worker: c006
  batch: 2
---

# Gather lip and absorbent wiper body

Organism: None reported (the wiper tool of a mobile manipulator; the source models the debris, not an animal).

Structure. A wiping face doing two different jobs: a straight thin leading edge that bears on the surface and displaces dry particles, backed by a compliant body that takes liquid into itself. In the model the state of each particle is either on the table or on the wiper, and one uptake coefficient switches between the two behaviours.

Function. One stroke either sweeps crumbs into a line or soaks up a spill, and the operational fact the paper states plainly is that a wiper cannot capture crumbs at all - they are gathered first and then removed by another method, a vacuum or being pushed into a bin. A planning constraint is added because wiping must keep the debris on the table rather than carry it off.

Mechanism. Uptake is a Poisson process acting only on particles that are simultaneously on the table and under the wiper, so liquid removal scales with contact area and dwell, while dry particles are simulated with zero uptake and are merely displaced by the strip the face sweeps. Sticking liquids (honey is named) sit between those two regimes, which is why one geometry cannot do both jobs. Reading it as a brick, the gather function wants a stiff straight edge aligned to the stroke and the absorb function wants thickness and void volume behind it, and the same straight edge is what drags debris out of a gap.

Scale: organism 0 to 0 mm; proposed brick 50 to 140 mm.

References:
- Robotic Table Wiping via Reinforcement Learning and Whole-body Trajectory Optimization (2022), arXiv:2210.10865
- Learning from Demonstration with Weakly Supervised Disentanglement (2020), arXiv:2006.09107

Notes. No organism, hence bio_scale_mm 0 by the library convention. OVERLAP: the absorbent half duplicates blk_sponge_tool_sheath_on_tapered_probe and the foam-core pad cards (Human palmar pad with foam core, blk_pad_plain), and the straight edge duplicates blk_damselfly_seta_backed_squeegee_lamina and tip_nail_scoop. What is new and worth keeping is the functional split stated from robot evidence rather than from biology: a wiper cannot capture dry debris, so a library needs a gather brick and an absorb brick, not one wet-wipe brick; and the constraint that the tool must not carry debris out of the cleaned region, which argues for an edge that leaves material behind it in a line. A PR2 sponge task (arXiv:2006.09107) independently names the two primitive motions, forcefully pressing a sponge and moving it along a surface. SCALE CHOICE: 50-140 mm is my proposal for a two-material tip that carries a 1-3 mm lip and 5-25 mm of void behind it; no source reports a printed wiper. CAVEATS: both evidence lists are empty on purpose - no source in this seed printed anything, and I will not infer a process. The liquid-uptake numbers were stripped with the equations, and printed TPU lattices are likely to hold far less than the fabric or sponge the sources actually used, so confidence is moderate.
