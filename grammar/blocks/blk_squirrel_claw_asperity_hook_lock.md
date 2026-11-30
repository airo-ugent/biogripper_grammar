---
id: blk_squirrel_claw_asperity_hook_lock
name: Squirrel claw asperity hook lock
organism: Sciurus carolinensis (eastern gray squirrel), on tree bark
structure: Curved sharply pointed claws on the digits, spaced so each finds its own
  surface defect. Pinto copies the principle with two metal fish-hook claws at the
  tip of each sprung arm, aimed at the asperities of hard bark.
function: Lets the animal stand on and arrest itself against a near-vertical rough
  surface without sustained squeezing force, so an arrival impact is converted into
  a hold.
mechanism: 'Each spine is a hook: it rides over the surface when loaded along the
  rake direction and digs into an asperity when loaded against it, so pull-out resistance
  grows with applied load instead of depending on squeeze preload. Discrete hooks
  tolerate badly mismatched geometry because only the hooks that meet a defect carry
  load. This locks an order of magnitude coarser than friction bristles, since engagement
  is binary per hook and it still works wet and dirty.'
bio_scale_mm:
- 5.0
- 20.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence:
- Arm and gripper-tip carrying structure of a spined perching robot, PLA and PETG,
  Xu 2024 (arXiv 2409.09203, Table I); the hook points themselves were metal fish
  hooks, not printed
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: hooks per fingertip
  min: 2
  max: 2
  unit: count
  note: Pinto uses 2 fish-hook claws per arm tip; a template would sweep 2-12
- name: substrate asperity size
  min: null
  max: null
  unit: mm
  note: source names hard tree bark asperities without dimensions; sets hook pitch
- name: hook rake angle
  min: null
  max: null
  unit: deg
  note: not reported by the source; template sweep parameter
- name: hook penetration depth
  min: null
  max: null
  unit: mm
  note: not reported; in a print it is limited by TPU point blunting
- name: point material
  min: null
  max: null
  unit: null
  note: printed TPU points blunt, so the brick may need a printed body with an inserted
    metal point as the source does
references:
- doi: null
  arxiv: '2409.09203'
  title: 'Pinto: A latched spring actuated robot for jumping and perching'
  year: 2024
  resolved: true
tags:
- lock
- grasp
- capture
- reach
confidence: 0.62
status: merged
restricted: false
notes: 'OVERLAP: sits between ''pad_scales'' (snake ventral scales, anisotropic friction,
  card blk_snake_scale) and ''pad_bristle'' (insect grooming setae and combs). Different
  enough to keep as its own brick because engagement here is load-proportional geometric
  interlock of a few large hooks rather than distributed friction anisotropy, so it
  survives cleaning grime where bristle friction fails, and it is the only lock in
  the library that grips a rough external surface instead of wrapping a convex object.
  Added value is the printed evidence: a perching gripper carrying spines on a PLA/PETG
  printed arm, holding with no active control at all. DOUBT: the source prints the
  arm, not the hooks, so no FDM print of the spines themselves is attested and point
  wear is unverified. bio_scale_mm [5,20] is my estimate of a squirrel digit with
  claws; the source reports only squirrel mass 400-600 g and robot mass 450 g, so
  the size is inferred, not quoted. print_scale_mm chosen as a fingertip insert sized
  to the reported two-hook concept within the 5-150 mm envelope.'
provenance:
  query: latching gripper
  seed: s032
  source: arxiv
  worker: s032
  batch: 1
---

# Squirrel claw asperity hook lock

Organism: Sciurus carolinensis (eastern gray squirrel), on tree bark.

Structure. Curved sharply pointed claws on the digits, spaced so each finds its own surface defect. Pinto copies the principle with two metal fish-hook claws at the tip of each sprung arm, aimed at the asperities of hard bark.

Function. Lets the animal stand on and arrest itself against a near-vertical rough surface without sustained squeezing force, so an arrival impact is converted into a hold.

Mechanism. Each spine is a hook: it rides over the surface when loaded along the rake direction and digs into an asperity when loaded against it, so pull-out resistance grows with applied load instead of depending on squeeze preload. Discrete hooks tolerate badly mismatched geometry because only the hooks that meet a defect carry load. This locks an order of magnitude coarser than friction bristles, since engagement is binary per hook and it still works wet and dirty.

Scale: organism 5 to 20 mm; proposed brick 15 to 45 mm.

FDM evidence:
- Arm and gripper-tip carrying structure of a spined perching robot, PLA and PETG, Xu 2024 (arXiv 2409.09203, Table I); the hook points themselves were metal fish hooks, not printed

References:
- Pinto: A latched spring actuated robot for jumping and perching (2024), arXiv:2409.09203

Notes. OVERLAP: sits between 'pad_scales' (snake ventral scales, anisotropic friction, card blk_snake_scale) and 'pad_bristle' (insect grooming setae and combs). Different enough to keep as its own brick because engagement here is load-proportional geometric interlock of a few large hooks rather than distributed friction anisotropy, so it survives cleaning grime where bristle friction fails, and it is the only lock in the library that grips a rough external surface instead of wrapping a convex object. Added value is the printed evidence: a perching gripper carrying spines on a PLA/PETG printed arm, holding with no active control at all. DOUBT: the source prints the arm, not the hooks, so no FDM print of the spines themselves is attested and point wear is unverified. bio_scale_mm [5,20] is my estimate of a squirrel digit with claws; the source reports only squirrel mass 400-600 g and robot mass 450 g, so the size is inferred, not quoted. print_scale_mm chosen as a fingertip insert sized to the reported two-hook concept within the 5-150 mm envelope.
