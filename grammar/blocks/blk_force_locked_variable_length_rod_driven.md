---
id: blk_force_locked_variable_length_rod_driven
name: Force-locked variable-length rod-driven helix
organism: No organism named (helical continuum mechanism); the tension-only vertebral
  column of quadruped mammals (Mammalia) is our library's closest analogue for a cable-loaded
  coil
structure: 'A continuous helical coil that acts as the spine, with driving rods running
  along it: pull one set to extend the coil, the other to contract it, and a lock
  holds whatever length it reaches. Bending comes from locally opening or closing
  the helix, not from discrete joints, and it reaches 180 degrees of bending.'
function: 'One element is long and soft when it must snake into a hard-to-reach place
  and short and rigid when it must push, covering reach and force in the same brick:
  extend to the surface, lock, press or scrape. Length change also buys workspace,
  which a fixed-length jammed finger cannot.'
mechanism: 'Antagonistic extension and contraction of the helix sets its length; once
  that length is force-locked an axial load path closes, so the structure carries
  load instead of continuing to unfold. King et al. measure that force locking raises
  axial stiffness directly and bending stiffness indirectly and anisotropically, with
  maximum bending stiffness along load paths that have a large axial component. Tensioning
  the driving rods in the locked state adds a further stiffness dial: bending stiffness
  rises proportionally with rod tension, with a dimensionless gain of 0.56, and average
  distal positioning error stays under 10 percent.'
bio_scale_mm:
- 50.0
- 200.0
print_scale_mm:
- 40.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- servo
- passive
parameters:
- name: bending range of motion
  min: 180
  max: 180
  unit: deg
  note: reported for their mechanism
- name: average distal positioning error
  min: null
  max: 10
  unit: '%'
  note: reported as under 10 percent; usable as an acceptance target for a printed
    coil finger
- name: dimensionless bending-stiffness gain from rod tension
  min: 0.56
  max: 0.56
  unit: '-'
  note: maximum reported, in the force-locked state; the pretension knob to reproduce
- name: helix pitch
  min: null
  max: null
  unit: mm
  note: not in the abstract; primary print variable, since pitch sets both extension
    travel and the locked load path
- name: coil mean diameter
  min: 15
  max: 40
  unit: mm
  note: my estimate for a finger-scale coil
- name: rod count and routing
  min: 3
  max: 4
  unit: '-'
  note: my estimate for antagonistic drive plus lock; source calls them driving rods
    without a number
- name: extension travel
  min: null
  max: null
  unit: mm
  note: variable-length capacity is the claim; no travel figure in the abstract
- name: lock engagement load
  min: null
  max: null
  unit: N
  note: force locking is load-triggered; threshold not in the abstract, and it is
    the first thing to measure on a print
references:
- doi: null
  arxiv: '2609.30759'
  title: Design and Characterization of a Variable-Length Continuum Mechanism with
    Force Locking
  year: 2026
  resolved: true
tags:
- reach
- stiffen
- lock
- scrape
- wipe
- wrap
confidence: 0.6
status: verified
restricted: false
notes: 'Abstract-only evidence (no text_file for this hit), so no material, no dimensions
  and no lock geometry; all sizes are estimates. Overlaps blk_counter_handed_helical_torsion_layer,
  blk_pretensioned_tension_only_spine_chain, blk_ratcheting_tendon_tensioning_spool
  / blk_ratcheting_tether_cleat_for_pretension (the lock) and blk_beaded_string. The
  transferable finding is the anisotropy: force locking helps most along load paths
  with a large axial component, so a printed coil finger should point its axis at
  the expected scrape or wipe reaction rather than resist bending in the abstract,
  and rod pretension is then a second, software-free stiffness dial. A PETG coil with
  a printed pawl and a TPU liner is a plausible reproduction, which is why confidence
  sits at 0.6 despite no print evidence; it is also the only card here whose stiffness
  switch needs neither vacuum nor air.'
provenance:
  query: variable stiffness continuum
  seed: j009
  source: arxiv
  worker: j009
  batch: 3
---

# Force-locked variable-length rod-driven helix

Organism: No organism named (helical continuum mechanism); the tension-only vertebral column of quadruped mammals (Mammalia) is our library's closest analogue for a cable-loaded coil.

Structure. A continuous helical coil that acts as the spine, with driving rods running along it: pull one set to extend the coil, the other to contract it, and a lock holds whatever length it reaches. Bending comes from locally opening or closing the helix, not from discrete joints, and it reaches 180 degrees of bending.

Function. One element is long and soft when it must snake into a hard-to-reach place and short and rigid when it must push, covering reach and force in the same brick: extend to the surface, lock, press or scrape. Length change also buys workspace, which a fixed-length jammed finger cannot.

Mechanism. Antagonistic extension and contraction of the helix sets its length; once that length is force-locked an axial load path closes, so the structure carries load instead of continuing to unfold. King et al. measure that force locking raises axial stiffness directly and bending stiffness indirectly and anisotropically, with maximum bending stiffness along load paths that have a large axial component. Tensioning the driving rods in the locked state adds a further stiffness dial: bending stiffness rises proportionally with rod tension, with a dimensionless gain of 0.56, and average distal positioning error stays under 10 percent.

Scale: organism 50 to 200 mm; proposed brick 40 to 140 mm.

References:
- Design and Characterization of a Variable-Length Continuum Mechanism with Force Locking (2026), arXiv:2609.30759

Notes. Abstract-only evidence (no text_file for this hit), so no material, no dimensions and no lock geometry; all sizes are estimates. Overlaps blk_counter_handed_helical_torsion_layer, blk_pretensioned_tension_only_spine_chain, blk_ratcheting_tendon_tensioning_spool / blk_ratcheting_tether_cleat_for_pretension (the lock) and blk_beaded_string. The transferable finding is the anisotropy: force locking helps most along load paths with a large axial component, so a printed coil finger should point its axis at the expected scrape or wipe reaction rather than resist bending in the abstract, and rod pretension is then a second, software-free stiffness dial. A PETG coil with a printed pawl and a TPU liner is a plausible reproduction, which is why confidence sits at 0.6 despite no print evidence; it is also the only card here whose stiffness switch needs neither vacuum nor air.
