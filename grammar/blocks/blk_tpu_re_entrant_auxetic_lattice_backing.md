---
id: blk_tpu_re_entrant_auxetic_lattice_backing
name: TPU re-entrant auxetic lattice backing
organism: none (FFF-printed 2D lattice block, used as a compliant footwear midsole
  in the source)
structure: A 2D lattice of repeating unit cells printed in TPU at one common volume
  fraction, in three families - re-entrant (auxetic), hexagonal and square - plus
  a blend that stacks the re-entrant and square forms so its properties fall between
  them. Loaded out of plane, perpendicular to the printed cell plane.
function: As a pad backing it keeps a broad, even pressure footprint on curved and
  concave surfaces, because an auxetic cell draws laterally toward the load instead
  of bulging away from it, and it dissipates energy in a long plateau rather than
  returning a sharp reaction. It is the cushion between a rigid finger link and whatever
  friction or microstructure face the job needs.
mechanism: Cell walls rotate and hinge rather than stretch, giving the classic elastic
  - plateau - densification response; the re-entrant geometry resists that rotation
  and so is the stiffest, the square cells keep rotating longest and so absorb the
  most energy, and the blend trades a little of each to remove the load-softening
  dip between the elastic peak and densification.
bio_scale_mm:
- 10.0
- 120.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence:
- re-entrant, hexagonal, square and blended 2D lattice compression specimens plus
  a lattice shoe sole, TPU filament by fused filament fabrication, Sreekanth & R.
  2025
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: cell_geometry
  min: null
  max: null
  unit: null
  note: 'categorical: re-entrant (auxetic) > hexagonal ~ square in stiffness; square
    best energy absorption; blend in between'
- name: volume_fraction
  min: null
  max: null
  unit: null
  note: all families printed at the same volume fraction to isolate geometry; the
    numeric value is not in the abstract I read
- name: cell_size_mm
  min: null
  max: null
  unit: null
  note: not reported in the abstract; library pad_core uses cell_mm 2-6 as its working
    envelope
- name: wall_thickness_mm
  min: null
  max: null
  unit: null
  note: not reported in the abstract
- name: load_direction
  min: null
  max: null
  unit: null
  note: uniaxial quasi-static out-of-plane compression; in-plane response differs
    and is not tested here
- name: blend_ratio
  min: null
  max: null
  unit: null
  note: fraction of re-entrant vs square in the blend lattice; the abstract states
    only that it interpolates the two
references:
- doi: 10.1177/14644207251345055
  arxiv: null
  title: 'Compression behaviour of TPU printed 2D lattice structures using fused filament
    fabrication: Characterization and applications'
  year: 2025
  resolved: true
tags:
- conform
- stiffen
- grasp
confidence: 0.75
status: merged
restricted: false
notes: 'OVERLAP, declared: this restates pad_core (core = auxetic_rib, cell_mm 2-6,
  wall_mm 0.8-1.6, material tpu95a) and touches pad_plain''s ''heel-pad compartmented
  lattice'' and wrist_buckle_ring''s ''buckling honeycomb bimodal-stiffness'' source.
  It is worth keeping because it is direct FDM evidence in TPU on the geometry choice,
  which those bricks do not have: it ranks re-entrant vs hexagonal vs square at equal
  volume fraction and says the blend removes the softening dip, so a pad_core template
  can pick cell geometry by required stiffness instead of guessing. It adds no measured
  value. DOUBT / LIMIT: I only saw the abstract - no text_file was provided for this
  hit and no numeric stiffness, yield strength or absorbed-energy value is visible,
  so every parameter above except load_direction is null rather than invented; whoever
  templates this must pull the full text first. The shoe sole is the only application
  the authors demonstrate, which is a passive cushion, not a gripper contact, so the
  adhesion and friction relevance is indirect (conformal pressure distribution, energy
  absorption on impact). bio_scale_mm is the printed device scale, not an organism:
  the source reports lattice blocks sized to a human midsole and no cell dimension,
  so 10-120 mm is the specimen/sole scale and it is flagged as an estimate. print_scale_mm
  20-60 mm is a fingertip or finger-segment backing that still fits at least a few
  full cells across the working face. No embedded instruction found (no full text
  fetched for this hit).'
provenance:
  query: TPU printed micropillars
  seed: g011
  source: s2
  worker: g011
  batch: 4
---

# TPU re-entrant auxetic lattice backing

Organism: none (FFF-printed 2D lattice block, used as a compliant footwear midsole in the source).

Structure. A 2D lattice of repeating unit cells printed in TPU at one common volume fraction, in three families - re-entrant (auxetic), hexagonal and square - plus a blend that stacks the re-entrant and square forms so its properties fall between them. Loaded out of plane, perpendicular to the printed cell plane.

Function. As a pad backing it keeps a broad, even pressure footprint on curved and concave surfaces, because an auxetic cell draws laterally toward the load instead of bulging away from it, and it dissipates energy in a long plateau rather than returning a sharp reaction. It is the cushion between a rigid finger link and whatever friction or microstructure face the job needs.

Mechanism. Cell walls rotate and hinge rather than stretch, giving the classic elastic - plateau - densification response; the re-entrant geometry resists that rotation and so is the stiffest, the square cells keep rotating longest and so absorb the most energy, and the blend trades a little of each to remove the load-softening dip between the elastic peak and densification.

Scale: organism 10 to 120 mm; proposed brick 20 to 60 mm.

FDM evidence:
- re-entrant, hexagonal, square and blended 2D lattice compression specimens plus a lattice shoe sole, TPU filament by fused filament fabrication, Sreekanth & R. 2025

References:
- Compression behaviour of TPU printed 2D lattice structures using fused filament fabrication: Characterization and applications (2025), doi:10.1177/14644207251345055

Notes. OVERLAP, declared: this restates pad_core (core = auxetic_rib, cell_mm 2-6, wall_mm 0.8-1.6, material tpu95a) and touches pad_plain's 'heel-pad compartmented lattice' and wrist_buckle_ring's 'buckling honeycomb bimodal-stiffness' source. It is worth keeping because it is direct FDM evidence in TPU on the geometry choice, which those bricks do not have: it ranks re-entrant vs hexagonal vs square at equal volume fraction and says the blend removes the softening dip, so a pad_core template can pick cell geometry by required stiffness instead of guessing. It adds no measured value. DOUBT / LIMIT: I only saw the abstract - no text_file was provided for this hit and no numeric stiffness, yield strength or absorbed-energy value is visible, so every parameter above except load_direction is null rather than invented; whoever templates this must pull the full text first. The shoe sole is the only application the authors demonstrate, which is a passive cushion, not a gripper contact, so the adhesion and friction relevance is indirect (conformal pressure distribution, energy absorption on impact). bio_scale_mm is the printed device scale, not an organism: the source reports lattice blocks sized to a human midsole and no cell dimension, so 10-120 mm is the specimen/sole scale and it is flagged as an estimate. print_scale_mm 20-60 mm is a fingertip or finger-segment backing that still fits at least a few full cells across the working face. No embedded instruction found (no full text fetched for this hit).
