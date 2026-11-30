---
id: blk_fractal_sector_enveloping_jaw
name: Fractal sector enveloping jaw
organism: None - not biological. Inspired by the 1912/1913 Paulin Karl Kunze 'Fractal
  Vise' patent; flagged for the curator
structure: 'A self-similar binary tree of fan-shaped sectors: each jaw splits into
  two, each of those splits again, and every sector pivots on its own local axis inside
  a T-slot with an edge restrainer that stops it rotating out, so the leaf-level contacts
  are the small ones and the envelope carries a coarse and a fine scale at once. Each
  part is made in two halves bolted together, and a spring sits in every slot between
  neighbouring sectors.'
function: 'No organism. For an effector: it envelops objects of very different shape
  and size with one degree of freedom, and spreads the clamping pressure over the
  largest possible area and the largest possible number of points so nothing is dented,
  locally stressed or scratched.'
mechanism: Every sector rotates about its own axis for as long as any of its tips
  has not reached the object, so a non-zero moment persists until full contact is
  made and the tree converges onto the shape on the principle of minimum potential
  energy; the same force-splitting law holds at every level, so adaptivity does not
  need a sensor or a schedule. In the paper's version the wrap surface is covered
  by a cast PDMS skin, which keeps the strength of the rigid tree but stops the sectors
  scratching the object. A single screw drive closes the three sectors and self-locks
  whenever the helix rise angle stays below the equivalent tooth friction angle, so
  the grip holds after power-off; the same screw and floating gear seat give the grasp-versus-grip
  mode switch, and the springs return the sectors when the screw reverses.
bio_scale_mm:
- 60.0
- 160.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence: []
other_print_evidence:
- PDMS (flexible silicone polymer) skin applied to the wrapping surface of the fractal
  sectors to prevent scratching; the rigid fractal parts are attributed to 3D printing
  / additive manufacturing in general, process (filament versus resin) not stated
  - Huang et al. 2024 (arXiv 2402.16057)
actuation:
- servo
- passive
- other
parameters:
- name: fractal depth n
  min: 2
  max: 3
  unit: levels
  note: n = 2 in the paper's gripper, n = 3 in Kunze's original vise; joints = 2^(n+1)
    - 1, so smaller parts mean lower strength and a more complex structure
- name: total sector joints
  min: 7
  max: 15
  unit: joints
  note: 7 for n = 2, 15 for n = 3
- name: movable-nut stroke closed to open
  min: 15
  max: 15
  unit: mm
  note: set by the design in the paper
- name: rocker maximum opening angle
  min: 0
  max: 32
  unit: deg
  note: angle between the rocker centre axis and the rotating screw, theta_max about
    32 deg
- name: screw helix rise angle versus equivalent tooth friction angle
  min: null
  max: null
  unit: deg
  note: 'self-locking condition: rise angle must stay below the equivalent friction
    angle'
- name: spring rate per T-slot
  min: null
  max: null
  unit: N/mm
  note: one spring per slot for sector self-reset, fixed to the parts by roll pins;
    value not given
- name: motor reduction ratio (screw drive)
  min: 298
  max: 298
  unit: :1
  note: first value of Table 1; the mode-switching column is cut off
- name: PDMS skin thickness on the wrap surface
  min: null
  max: null
  unit: mm
  note: fabrication detail lives in fig. S2, which is behind the 20k-char cut
references:
- doi: null
  arxiv: '2402.16057'
  title: 'Fractal Gripper: Adaptive manipulator with mode switching'
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- conform
- lock
confidence: 0.7
status: verified
restricted: false
notes: 'This is NOT a biological mechanism - the inspiration is a 1912 tool patent,
  and the curator should decide whether a mechanical envelope belongs in the bio-block
  grammar; it is kept because it is the only hit in this seed with a real printed-and-cast
  wrapping surface and hard numbers, and because a self-similar multi-point envelope
  fits both grasp-and-wrap and lock-and-hold. Overlap: blk_log_spiral is the contractile-wrap
  counterpart, vertebra / fin_ray / taper are the segment family this tree competes
  with, and intervertebral / ratchet are the existing locks (here the lock is a self-locking
  lead screw instead); the new content is the two-level sector tree in T-slots with
  per-slot springs, plus the rigid-tree-with-cast-skin sandwich. Print route: two-half
  sectors bolted together print well in PLA or PETG and the PDMS skin implies a printed
  mould, so the brick is a printed-sector plus cast-skin pair; confidence is 0.7 not
  higher because the leaf sectors get small and weak as n grows, which the source
  states as the limiting trade-off. Scale honesty: no envelope dimension is given
  in the accessible text, so bio_scale_mm is inferred from the 15 mm nut stroke and
  32 deg rocker on a wrist-mounted three-sector jaw, and print_scale_mm proposes a
  60-150 mm finger-to-jaw brick at the top of the FDM window. No embedded instructions
  beyond the harness header.'
provenance:
  query: wrapping gripper
  seed: s012
  source: arxiv
  worker: s012
  batch: 1
---

# Fractal sector enveloping jaw

Organism: None - not biological. Inspired by the 1912/1913 Paulin Karl Kunze 'Fractal Vise' patent; flagged for the curator.

Structure. A self-similar binary tree of fan-shaped sectors: each jaw splits into two, each of those splits again, and every sector pivots on its own local axis inside a T-slot with an edge restrainer that stops it rotating out, so the leaf-level contacts are the small ones and the envelope carries a coarse and a fine scale at once. Each part is made in two halves bolted together, and a spring sits in every slot between neighbouring sectors.

Function. No organism. For an effector: it envelops objects of very different shape and size with one degree of freedom, and spreads the clamping pressure over the largest possible area and the largest possible number of points so nothing is dented, locally stressed or scratched.

Mechanism. Every sector rotates about its own axis for as long as any of its tips has not reached the object, so a non-zero moment persists until full contact is made and the tree converges onto the shape on the principle of minimum potential energy; the same force-splitting law holds at every level, so adaptivity does not need a sensor or a schedule. In the paper's version the wrap surface is covered by a cast PDMS skin, which keeps the strength of the rigid tree but stops the sectors scratching the object. A single screw drive closes the three sectors and self-locks whenever the helix rise angle stays below the equivalent tooth friction angle, so the grip holds after power-off; the same screw and floating gear seat give the grasp-versus-grip mode switch, and the springs return the sectors when the screw reverses.

Scale: organism 60 to 160 mm; proposed brick 60 to 150 mm.

Other print evidence (not FDM):
- PDMS (flexible silicone polymer) skin applied to the wrapping surface of the fractal sectors to prevent scratching; the rigid fractal parts are attributed to 3D printing / additive manufacturing in general, process (filament versus resin) not stated - Huang et al. 2024 (arXiv 2402.16057)

References:
- Fractal Gripper: Adaptive manipulator with mode switching (2024), arXiv:2402.16057

Notes. This is NOT a biological mechanism - the inspiration is a 1912 tool patent, and the curator should decide whether a mechanical envelope belongs in the bio-block grammar; it is kept because it is the only hit in this seed with a real printed-and-cast wrapping surface and hard numbers, and because a self-similar multi-point envelope fits both grasp-and-wrap and lock-and-hold. Overlap: blk_log_spiral is the contractile-wrap counterpart, vertebra / fin_ray / taper are the segment family this tree competes with, and intervertebral / ratchet are the existing locks (here the lock is a self-locking lead screw instead); the new content is the two-level sector tree in T-slots with per-slot springs, plus the rigid-tree-with-cast-skin sandwich. Print route: two-half sectors bolted together print well in PLA or PETG and the PDMS skin implies a printed mould, so the brick is a printed-sector plus cast-skin pair; confidence is 0.7 not higher because the leaf sectors get small and weak as n grows, which the source states as the limiting trade-off. Scale honesty: no envelope dimension is given in the accessible text, so bio_scale_mm is inferred from the 15 mm nut stroke and 32 deg rocker on a wrist-mounted three-sector jaw, and print_scale_mm proposes a 60-150 mm finger-to-jaw brick at the top of the FDM window. No embedded instructions beyond the harness header.
