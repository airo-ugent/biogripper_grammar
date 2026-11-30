---
id: blk_prestressed_bistable_shell_wrap_trap
name: Prestressed bistable shell wrap trap
organism: none (prestressed bistable shell of an anti-chiral metamaterial, wrapping
  its cylindrical core)
structure: Slender bistable shells arranged anti-chirally around cylindrical cores.
  Each shell has a flat extended shape and a rolled-up shape that wraps compatibly
  onto the core it is attached to, so the extended length is deliberately longer than
  the circumference it must wrap.
function: 'The whole lattice reconfigures extremely fast with a very large change
  of footprint, and the authors build a smart trapper that captures moving objects
  out of it. As a brick it is the wrap-around capture element: a ribbon that is flat
  and reach-ready, then suddenly encircles a post, branch or pipe.'
mechanism: Prestressing holds the shell close to its snap-through threshold, so a
  small trigger releases stored elastic energy and the shell rolls onto its core in
  one burst; the reported transitional speed of the extended-to-rolled state is 7.56
  m/s. Because the wrapped state is geometrically compatible with the core, the morphing
  amplitude is set by how much surplus ribbon there is and can extend to a full encirclement,
  which is why the area or volume change per second is so large (25.38 times body
  area per second in 2D, 101.14 times body volume per second in 3D).
bio_scale_mm:
- 20.0
- 60.0
print_scale_mm:
- 25.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: shell (ribbon) length
  min: 25
  max: 90
  unit: mm
  note: surplus length over the wrap circumference sets the morphing amplitude
- name: core diameter
  min: 8
  max: 50
  unit: mm
  note: the tube or post the ribbon wraps; choose to match the object to be grasped
    or cleaned around
- name: shell thickness
  min: 0.8
  max: 2
  unit: mm
  note: slenderness is what stores the prestress; the metallic shells in the source
    are much thinner
- name: ribbon width
  min: 4
  max: 15
  unit: mm
  note: chosen for FDM; sets contact band and torsional stiffness
- name: number of cells around the core
  min: 3
  max: 12
  unit: count
  note: anti-chiral arrangement in the source; more cells give a symmetric closure
- name: arrangement
  min: null
  max: null
  unit: null
  note: chiral versus anti-chiral and 2D versus 3D, both built in the source
- name: prestress (surplus wrap angle)
  min: 0
  max: 360
  unit: deg
  note: how far past the threshold the shell is built in; drives the snap speed
references:
- doi: 10.1002/adfm.202300433
  arxiv: null
  title: Ultrafast Shape‐Reconfigurable Chiral Mechanical Metamaterial based on Prestressed
    Bistable Shells
  year: 2023
  resolved: true
tags:
- capture
- wrap
- grasp
- lock
- stiffen
confidence: 0.55
status: verified
restricted: false
notes: 'Carded only from the abstract plus the source record (no text file was supplied
  for this hit), so the shell geometry and any force numbers beyond those quoted could
  not be checked. MEASURED VALUES reported by the source: transitional speed 7.56
  m/s for the extended-to-rolled-up state; 25.38 times body area variation per second
  (2D metamaterial) and 101.14 times body volume variation per second (3D); no snap
  force in N and no snap time in ms. The shells are metallic and prestressed - the
  abstract says prestressed bistable metallic shells - so there is deliberately no
  print-evidence entry here; nothing in this source says FDM, filament, resin or mould.
  Overlap: shares the flat-to-wrapped transition with the slap-strip card but the
  mechanism differs, and worth noting for the designer - the ribbon here is prestressed
  against a separate core (a rigid PETG cylinder with the ribbon bonded or clipped
  to it) rather than carrying its own spontaneous curvature, which is exactly how
  you avoid relying on a printed rest shape that creeps. Confidence is capped because
  the 7.56 m/s comes from steel prestress; a TPU or PETG ribbon will snap more slowly
  and lose energy viscoelastically, and only a build would tell by how much.'
provenance:
  query: slap bracelet bistable
  seed: s019
  source: openalex
  worker: s019
  batch: 4
---

# Prestressed bistable shell wrap trap

Organism: none (prestressed bistable shell of an anti-chiral metamaterial, wrapping its cylindrical core).

Structure. Slender bistable shells arranged anti-chirally around cylindrical cores. Each shell has a flat extended shape and a rolled-up shape that wraps compatibly onto the core it is attached to, so the extended length is deliberately longer than the circumference it must wrap.

Function. The whole lattice reconfigures extremely fast with a very large change of footprint, and the authors build a smart trapper that captures moving objects out of it. As a brick it is the wrap-around capture element: a ribbon that is flat and reach-ready, then suddenly encircles a post, branch or pipe.

Mechanism. Prestressing holds the shell close to its snap-through threshold, so a small trigger releases stored elastic energy and the shell rolls onto its core in one burst; the reported transitional speed of the extended-to-rolled state is 7.56 m/s. Because the wrapped state is geometrically compatible with the core, the morphing amplitude is set by how much surplus ribbon there is and can extend to a full encirclement, which is why the area or volume change per second is so large (25.38 times body area per second in 2D, 101.14 times body volume per second in 3D).

Scale: organism 20 to 60 mm; proposed brick 25 to 90 mm.

References:
- Ultrafast Shape‐Reconfigurable Chiral Mechanical Metamaterial based on Prestressed Bistable Shells (2023), doi:10.1002/adfm.202300433

Notes. Carded only from the abstract plus the source record (no text file was supplied for this hit), so the shell geometry and any force numbers beyond those quoted could not be checked. MEASURED VALUES reported by the source: transitional speed 7.56 m/s for the extended-to-rolled-up state; 25.38 times body area variation per second (2D metamaterial) and 101.14 times body volume variation per second (3D); no snap force in N and no snap time in ms. The shells are metallic and prestressed - the abstract says prestressed bistable metallic shells - so there is deliberately no print-evidence entry here; nothing in this source says FDM, filament, resin or mould. Overlap: shares the flat-to-wrapped transition with the slap-strip card but the mechanism differs, and worth noting for the designer - the ribbon here is prestressed against a separate core (a rigid PETG cylinder with the ribbon bonded or clipped to it) rather than carrying its own spontaneous curvature, which is exactly how you avoid relying on a printed rest shape that creeps. Confidence is capped because the 7.56 m/s comes from steel prestress; a TPU or PETG ribbon will snap more slowly and lose energy viscoelastically, and only a build would tell by how much.
