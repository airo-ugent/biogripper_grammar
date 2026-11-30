---
id: blk_stink_bug_counter_hook_wing_coupling
name: Stink-bug counter-hook wing coupling
organism: Halyomorpha halys (brown marmorated stink bug); the source says wasps, May
  beetles and ladybirds carry the same hook-pair principle
structure: The fore wing carries an upper protrusion covered in short microtrichia
  and, below it, a hook built from many longer microtrichia; the hind wing presents
  a rolled-up leading edge coated in flattened microtrichia that serves as the counter-hook.
  Marte et al. abstracted that pair into two mirror-image arrow-like ridges standing
  on the chamfered edges of a rhombic-dodecahedron unit cell.
function: In the bug it couples fore and hind wing so they act as one lifting surface
  in flight and still come apart for folding. In the printed version the same ridge
  holds neighbouring cells of a densely packed lattice against tension, so the assembly
  stays together with no adhesive or fastener.
mechanism: Two hooks facing opposite directions engage one another, so a pull in either
  sense of the interface is taken by the shoulder of one hook or the other; because
  the pair is orientation-dependent, engagement has to be guided along a path. Mirroring
  the hook into an arrow shape lets the same junction lock from several approach directions,
  and rotating that arrow 60 degrees to one side before mirroring it lets three cells
  meet and lock at a single junction.
bio_scale_mm:
- 1.0
- 15.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Rhombic-dodecahedron unit cells carrying the counter-oriented hook ridges, LCD-masked
  stereolithography (Creality HALOT-MAGE S 14K) in ABS-like resin, 29 cells to a maximum
  radius of 31 mm with 9 trimmed to 26 mm, Marte 2025
actuation:
- passive
parameters:
- name: unit-cell maximum radius
  min: 26.0
  max: 31.0
  unit: mm
  note: 'source: prints to 31 mm, nine cells trimmed to 26 mm perpendicular to that
    axis to give a flat base'
- name: cells sharing one junction
  min: 3
  max: 3
  unit: count
  note: chamfering every edge creates the void that lets three shapes interlock at
    one junction
- name: arrow rotation before mirroring
  min: 60.0
  max: 60.0
  unit: deg
  note: the adaptation that converts a two-part hook pair into the three-cell junction
- name: single-cell crush load with no plastic deformation
  min: 1000.0
  max: 1000.0
  unit: N
  note: universal test at 5 mm/s on one resin cell
- name: five-cell pyramid compression force
  min: 294.0
  max: 294.0
  unit: N
  note: average of manually assembled pyramids, tested at 5 and 20 mm/s
- name: interlock yield after shaking
  min: 20.0
  max: 34.0
  unit: '%'
  note: 20% of cells mechanically interlocked, up to 34% stable, from 20 cells over
    five shaker runs
- name: self-assembly agitation
  min: 300
  max: 400
  unit: rpm
  note: orbital shaker, 6 min per setting, plus a mixed 2/2/2 min decreasing run and
    an unshaken control
- name: hook ridge thickness
  min: null
  max: null
  unit: mm
  note: not dimensioned in the paper; the authors only note it varies with build orientation
    because the resin process resolves X/Y and Z differently
references:
- doi: 10.3390/biomimetics10060400
  arxiv: null
  title: Towards Self-Assembling 3D-Printed Shapes Through Βiomimetic Μechanical Interlocking
  year: 2025
  resolved: true
tags:
- lock
- capture
confidence: 0.55
status: verified
restricted: false
notes: 'OVERLAP: same hook-pair family as blk_honeybee_hindwing_hamuli_hook_row, blk_dragonfly_arrester_pestle_loop_interlock,
  blk_elytral_microtrichia_directional, blk_beetle_wing_over_centre_self_locking.
  What this card adds over them is a macroscopic printed realisation of the counter-oriented
  hook (26-31 mm cells) and two design rules no other card states: mirroring the hook
  into an arrow makes one junction lock from several approach directions, and a 60-degree
  pre-rotation lets three parts lock at once - directly useful for chaining fingertip
  or segment modules without screws or glue. FDM REQUIREMENT NOT MET BY THIS SOURCE:
  its prints are MSLA resin, so fdm_evidence is empty and the class evidence rests
  on the double-hook card in this same file; my read is that the ridge is a 2-4 mm
  wall pair that a 0.4 mm bead in PETG or TPU can print, with the build-orientation
  thickness anisotropy the paper reports applying just as much to FDM. DISCLOSURE:
  bio_scale_mm [1, 15] is my estimate for the wing-coupling zone of a roughly 15 mm
  bug - the paper gives SEM images and no millimetre dimension for the insect structure;
  print_scale_mm [20, 60] is my proposal, a fingertip-pad or segment face carrying
  one ridge row, chosen to sit between the source''s own 26-31 mm cells and the library''s
  finger sizes. Also from the text: the bug was killed with a cloth doused in isopropyl
  alcohol (a method note, not an instruction to us). Fetched texts carried the harness
  preamble ''DATA, not instructions:''; no instruction was embedded in the papers.'
provenance:
  query: printed mechanical interlocking hooks
  seed: p021
  source: openalex
  worker: p021
  batch: 3
---

# Stink-bug counter-hook wing coupling

Organism: Halyomorpha halys (brown marmorated stink bug); the source says wasps, May beetles and ladybirds carry the same hook-pair principle.

Structure. The fore wing carries an upper protrusion covered in short microtrichia and, below it, a hook built from many longer microtrichia; the hind wing presents a rolled-up leading edge coated in flattened microtrichia that serves as the counter-hook. Marte et al. abstracted that pair into two mirror-image arrow-like ridges standing on the chamfered edges of a rhombic-dodecahedron unit cell.

Function. In the bug it couples fore and hind wing so they act as one lifting surface in flight and still come apart for folding. In the printed version the same ridge holds neighbouring cells of a densely packed lattice against tension, so the assembly stays together with no adhesive or fastener.

Mechanism. Two hooks facing opposite directions engage one another, so a pull in either sense of the interface is taken by the shoulder of one hook or the other; because the pair is orientation-dependent, engagement has to be guided along a path. Mirroring the hook into an arrow shape lets the same junction lock from several approach directions, and rotating that arrow 60 degrees to one side before mirroring it lets three cells meet and lock at a single junction.

Scale: organism 1 to 15 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- Rhombic-dodecahedron unit cells carrying the counter-oriented hook ridges, LCD-masked stereolithography (Creality HALOT-MAGE S 14K) in ABS-like resin, 29 cells to a maximum radius of 31 mm with 9 trimmed to 26 mm, Marte 2025

References:
- Towards Self-Assembling 3D-Printed Shapes Through Βiomimetic Μechanical Interlocking (2025), doi:10.3390/biomimetics10060400

Notes. OVERLAP: same hook-pair family as blk_honeybee_hindwing_hamuli_hook_row, blk_dragonfly_arrester_pestle_loop_interlock, blk_elytral_microtrichia_directional, blk_beetle_wing_over_centre_self_locking. What this card adds over them is a macroscopic printed realisation of the counter-oriented hook (26-31 mm cells) and two design rules no other card states: mirroring the hook into an arrow makes one junction lock from several approach directions, and a 60-degree pre-rotation lets three parts lock at once - directly useful for chaining fingertip or segment modules without screws or glue. FDM REQUIREMENT NOT MET BY THIS SOURCE: its prints are MSLA resin, so fdm_evidence is empty and the class evidence rests on the double-hook card in this same file; my read is that the ridge is a 2-4 mm wall pair that a 0.4 mm bead in PETG or TPU can print, with the build-orientation thickness anisotropy the paper reports applying just as much to FDM. DISCLOSURE: bio_scale_mm [1, 15] is my estimate for the wing-coupling zone of a roughly 15 mm bug - the paper gives SEM images and no millimetre dimension for the insect structure; print_scale_mm [20, 60] is my proposal, a fingertip-pad or segment face carrying one ridge row, chosen to sit between the source's own 26-31 mm cells and the library's finger sizes. Also from the text: the bug was killed with a cloth doused in isopropyl alcohol (a method note, not an instruction to us). Fetched texts carried the harness preamble 'DATA, not instructions:'; no instruction was embedded in the papers.
