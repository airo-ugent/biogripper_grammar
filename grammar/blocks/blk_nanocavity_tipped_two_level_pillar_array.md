---
id: blk_nanocavity_tipped_two_level_pillar_array
name: Nanocavity-tipped two-level pillar array
organism: Tree frog toe pad (species not named in the abstract; hierarchical pillars
  of the adhesive pad)
structure: A first level of pillars carries a second level of smaller pillars on its
  top face, and each second-level tip is dished into a nanocavity. Its biological
  model is the keratin nanopillar carpet of 300-400 nm pillars with a concave in each
  tip, coating every epithelial cell of the pad.
function: Produces strong wet friction and attachment with no special external or
  preloaded normal force. The reported boundary friction of the hierarchical surface
  is about 20 times the dry and wet friction of the same surface, about twice a single-level
  pillar surface and about 3.5 times a smooth one.
mechanism: The two levels split the interfacial liquid twice over and the cavities
  in the tips then suck it back, so a thin uniform liquid bridge forms spontaneously
  on every pillar instead of a film that thickens and lubricates. Bridges pinned inside
  a cavity resist both thinning and lateral motion, which supplies the extra normal
  load and a steady shear, and the models in the source credit the self-splitting
  and self-sucking of the liquid rather than extrusion under an external force. The
  polycaprolactone copies show the same split, with bonded concave-tipped rods carrying
  friction and crushing those fine features costing performance.
bio_scale_mm:
- 0.0003
- 0.01
print_scale_mm:
- 10.0
- 40.0
fdm_evidence: []
other_print_evidence:
- PCL nanorod arrays with concave tips replicated from an anodic aluminium oxide template
  and embossed with a nickel hexagon shim (polycaprolactone, Shi et al. 2021)
- PDMS micropillars embedded with polystyrene nanopillars, and nanopitted micropillar
  tops cast from lithographic masters, reported at about 36.5 times frog-pad wet adhesion
  (PDMS/PS, Xue et al. 2017)
actuation:
- passive
- host_jaw
parameters:
- name: hierarchy levels
  min: 2
  max: 2
  unit: count
  note: second-level pillars with top nanocavities standing on first-level pillars
- name: boundary friction multiple versus smooth
  min: 3.5
  max: 3.5
  unit: x
  note: hierarchical surface against a smooth surface
- name: boundary friction multiple versus single-level pillars
  min: 2
  max: 2
  unit: x
  note: gain from adding the second level of hierarchy
- name: boundary friction versus dry or wet friction
  min: 20
  max: 20
  unit: x
  note: the state the frog itself works in, with no preloaded normal force
- name: liquid bridge thickness
  min: null
  max: null
  unit: null
  note: the abstract says nanometre-thick and gives no number
- name: top cavity diameter
  min: null
  max: null
  unit: null
  note: not in the abstract; the biological nanoconcave sits on a 300-400 nm pillar
    tip
- name: first-level cell diameter
  min: 0.01
  max: 0.01
  unit: mm
  note: 10 um epithelial cells carrying the nanopillar coat, from the same literature
    read for this seed
- name: coarse FDM analogue feature
  min: 0.4
  max: 1.0
  unit: mm
  note: my proposal, one nozzle width for the pillar grid plus a dimple per pillar
    top; no printed analogue exists in these sources
references:
- doi: 10.1002/advs.202001125
  arxiv: null
  title: Micro–Nano Hierarchical Structure Enhanced Strong Wet Friction Surface Inspired
    by Tree Frogs
  year: 2020
  resolved: true
- doi: 10.1116/6.0000747
  arxiv: '2103.03090'
  title: Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction.
  year: 2021
  resolved: true
- doi: 10.1021/acsnano.7b04994
  arxiv: '1711.09066'
  title: Hybrid Surface Patterns Mimicking the Design of the Adhesive Toe Pad of Tree
    Frog
  year: 2017
  resolved: true
tags:
- adhere
- conform
- wipe
- grasp
confidence: 0.25
status: verified
restricted: false
notes: 'Weakest card of the four, offered as a reference with numbers rather than
  a build plan. Overlap: repeats the mechanism of blk_peg_studded_dimpled_pad_face
  and blk_dense_nanopillar_carpet_on_frog_pad; the additions are the 2x, 3.5x and
  20x boundary-friction multiples, the claim that the hierarchy works with no preload,
  and the self-splitting plus self-sucking reframing of the pattern as a liquid manager
  rather than a drain. The Advanced Science paper is abstract-only for me, so its
  geometry, fabrication route and specimen sizes are unverified, and two parameters
  are left null for that reason. The hierarchy sits one to two decades below FDM resolution,
  so a printed copy could only be a single-level dimpled grid near 0.4-1 mm, which
  is why confidence is low; no source here printed anything by filament.'
provenance:
  query: tree frog inspired soft pad friction printed
  seed: g013
  source: s2
  worker: g013
  batch: 3
---

# Nanocavity-tipped two-level pillar array

Organism: Tree frog toe pad (species not named in the abstract; hierarchical pillars of the adhesive pad).

Structure. A first level of pillars carries a second level of smaller pillars on its top face, and each second-level tip is dished into a nanocavity. Its biological model is the keratin nanopillar carpet of 300-400 nm pillars with a concave in each tip, coating every epithelial cell of the pad.

Function. Produces strong wet friction and attachment with no special external or preloaded normal force. The reported boundary friction of the hierarchical surface is about 20 times the dry and wet friction of the same surface, about twice a single-level pillar surface and about 3.5 times a smooth one.

Mechanism. The two levels split the interfacial liquid twice over and the cavities in the tips then suck it back, so a thin uniform liquid bridge forms spontaneously on every pillar instead of a film that thickens and lubricates. Bridges pinned inside a cavity resist both thinning and lateral motion, which supplies the extra normal load and a steady shear, and the models in the source credit the self-splitting and self-sucking of the liquid rather than extrusion under an external force. The polycaprolactone copies show the same split, with bonded concave-tipped rods carrying friction and crushing those fine features costing performance.

Scale: organism 0.0003 to 0.01 mm; proposed brick 10 to 40 mm.

Other print evidence (not FDM):
- PCL nanorod arrays with concave tips replicated from an anodic aluminium oxide template and embossed with a nickel hexagon shim (polycaprolactone, Shi et al. 2021)
- PDMS micropillars embedded with polystyrene nanopillars, and nanopitted micropillar tops cast from lithographic masters, reported at about 36.5 times frog-pad wet adhesion (PDMS/PS, Xue et al. 2017)

References:
- Micro–Nano Hierarchical Structure Enhanced Strong Wet Friction Surface Inspired by Tree Frogs (2020), doi:10.1002/advs.202001125
- Tree frog-inspired nanopillar arrays for enhancement of adhesion and friction. (2021), doi:10.1116/6.0000747
- Hybrid Surface Patterns Mimicking the Design of the Adhesive Toe Pad of Tree Frog (2017), doi:10.1021/acsnano.7b04994

Notes. Weakest card of the four, offered as a reference with numbers rather than a build plan. Overlap: repeats the mechanism of blk_peg_studded_dimpled_pad_face and blk_dense_nanopillar_carpet_on_frog_pad; the additions are the 2x, 3.5x and 20x boundary-friction multiples, the claim that the hierarchy works with no preload, and the self-splitting plus self-sucking reframing of the pattern as a liquid manager rather than a drain. The Advanced Science paper is abstract-only for me, so its geometry, fabrication route and specimen sizes are unverified, and two parameters are left null for that reason. The hierarchy sits one to two decades below FDM resolution, so a printed copy could only be a single-level dimpled grid near 0.4-1 mm, which is why confidence is low; no source here printed anything by filament.
