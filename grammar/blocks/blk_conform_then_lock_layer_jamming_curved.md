---
id: blk_conform_then_lock_layer_jamming_curved
name: Conform-then-lock layer-jamming curved liner
organism: none (layer-jamming socket liner worn on a human residual limb; no biological
  mechanism is studied in the record)
structure: 'Title-level record only: a prosthetic socket whose wall is a layer-jamming
  stack that changes both stiffness and shape, i.e. a curved shell of stacked plies
  laid loose against a surface and then clamped. Proposed brick: that shell as a pad
  carrier on the gripper face, loose enough to drape over a concave bowl or a 63 mm
  pipe and locked once it has taken the curvature.'
function: For the wearer the socket opens to be put on and follows a limb whose volume
  changes, then holds the adopted shape rigidly under load. For the gripper the transfer
  is a wiping interface that conforms to a curved target and then stops moving, so
  cloth or sponge keeps its contact patch while the arm pushes sideways.
mechanism: Stacked plies bend freely while their faces are separated; clamping them
  normal to the faces makes friction carry the shear, so the shell behaves as one
  thick curved beam and its stiffness rises with clamp load. Because the clamp also
  fixes the ply positions relative to one another, the shell keeps the curvature it
  was pressed into, which is why one stack can set shape and stiffness at the same
  time. Nothing in this record says how the clamp force is applied; in the rest of
  the layer-jamming literature it is a vacuum bag or an axial tendon pull (Ham 2022).
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 50.0
- 120.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: plies in the shell wall
  min: null
  max: null
  unit: count
  note: not reported; 3-5 plies keep the loose shell drapeable over a double curvature
- name: ply thickness
  min: null
  max: null
  unit: mm
  note: not reported; propose 0.8-1.6 mm, printed PETG shells or a printed TPU sheet
    per ply
- name: shell curvature radius
  min: null
  max: null
  unit: mm
  note: not reported; the task set needs about 31.5 mm (convex 63 mm pipe) up to a
    bowl of roughly 100 mm
- name: clamp route
  min: null
  max: null
  unit: null
  note: unreported in this record; a vacuum bag and an axial or strap tension both
    work in the wider layer-jamming literature and the brick has to pick one
- name: springback after release
  min: null
  max: null
  unit: deg
  note: not reported; the claim worth a coupon test is how much of the adopted curvature
    survives unjamming
references:
- doi: 10.26226/m.633f3e5d7db9eff49f6b135e
  arxiv: null
  title: Variable stiffness and shape prosthetic socket based on layer jamming technology
  year: 2022
  resolved: true
- doi: 10.1109/biorob52689.2022.9925341
  arxiv: null
  title: Development of soft variable stiffness actuator with tendon-driven layer
    jamming mechanism
  year: 2022
  resolved: true
tags:
- conform
- lock
- stiffen
- wipe
confidence: 0.3
status: verified
restricted: false
notes: 'WEAKEST CARD IN THE SEED, kept because it is the only hit that couples shape
  change with stiffness change, which is what a curved-surface wiping interface needs.
  EVIDENCE: no abstract, no text_file, no authors that read as a journal paper (Holle),
  and the DOI is a repository handle (10.26226/m.<hex>) that may resolve to a thesis
  or a dataset item rather than a peer-reviewed article, so verify must resolve it
  before this counts as a reference for the mechanism. Everything above the first
  sentence of structure is our proposal, not the source. ACTUATION is deliberately
  [passive, other]: the class asks for tendon or servo but this record states nothing
  about how the stack is clamped, and tendon would be an unsupported claim; if the
  full text turns out to use a vacuum bag it is off-criterion for class (a). OVERLAP:
  blk_conform_then_lock_dual_layer_jamming (two-chamber particle and layer bed, palm),
  blk_vacuum_jammed_mail_wrist_cuff (vacuum-jammed printed mail over a joint) and
  blk_pleated_skin_rigid_liner_jamming_palm all do the conform-then-lock job already,
  so treat this as a merge candidate unless the text shows a mechanically clamped
  curved shell; what it could add is the dual duty (shape and stiffness from one stack)
  and a shell rather than a palm or cuff. bio_scale_mm [0,0], no organism; print_scale_mm
  50-120 mm is our sizing for a pad carrier over the task-set curvatures, not a source
  value. No print evidence at all, so both evidence lists are empty. INSTRUCTIONS
  IN DATA: none.'
provenance:
  query: layer jamming tendon tension stiffness
  seed: j029
  source: crossref
  worker: j029
  batch: 3
---

# Conform-then-lock layer-jamming curved liner

Organism: none (layer-jamming socket liner worn on a human residual limb; no biological mechanism is studied in the record).

Structure. Title-level record only: a prosthetic socket whose wall is a layer-jamming stack that changes both stiffness and shape, i.e. a curved shell of stacked plies laid loose against a surface and then clamped. Proposed brick: that shell as a pad carrier on the gripper face, loose enough to drape over a concave bowl or a 63 mm pipe and locked once it has taken the curvature.

Function. For the wearer the socket opens to be put on and follows a limb whose volume changes, then holds the adopted shape rigidly under load. For the gripper the transfer is a wiping interface that conforms to a curved target and then stops moving, so cloth or sponge keeps its contact patch while the arm pushes sideways.

Mechanism. Stacked plies bend freely while their faces are separated; clamping them normal to the faces makes friction carry the shear, so the shell behaves as one thick curved beam and its stiffness rises with clamp load. Because the clamp also fixes the ply positions relative to one another, the shell keeps the curvature it was pressed into, which is why one stack can set shape and stiffness at the same time. Nothing in this record says how the clamp force is applied; in the rest of the layer-jamming literature it is a vacuum bag or an axial tendon pull (Ham 2022).

Scale: organism 0 to 0 mm; proposed brick 50 to 120 mm.

References:
- Variable stiffness and shape prosthetic socket based on layer jamming technology (2022), doi:10.26226/m.633f3e5d7db9eff49f6b135e
- Development of soft variable stiffness actuator with tendon-driven layer jamming mechanism (2022), doi:10.1109/biorob52689.2022.9925341

Notes. WEAKEST CARD IN THE SEED, kept because it is the only hit that couples shape change with stiffness change, which is what a curved-surface wiping interface needs. EVIDENCE: no abstract, no text_file, no authors that read as a journal paper (Holle), and the DOI is a repository handle (10.26226/m.<hex>) that may resolve to a thesis or a dataset item rather than a peer-reviewed article, so verify must resolve it before this counts as a reference for the mechanism. Everything above the first sentence of structure is our proposal, not the source. ACTUATION is deliberately [passive, other]: the class asks for tendon or servo but this record states nothing about how the stack is clamped, and tendon would be an unsupported claim; if the full text turns out to use a vacuum bag it is off-criterion for class (a). OVERLAP: blk_conform_then_lock_dual_layer_jamming (two-chamber particle and layer bed, palm), blk_vacuum_jammed_mail_wrist_cuff (vacuum-jammed printed mail over a joint) and blk_pleated_skin_rigid_liner_jamming_palm all do the conform-then-lock job already, so treat this as a merge candidate unless the text shows a mechanically clamped curved shell; what it could add is the dual duty (shape and stiffness from one stack) and a shell rather than a palm or cuff. bio_scale_mm [0,0], no organism; print_scale_mm 50-120 mm is our sizing for a pad carrier over the task-set curvatures, not a source value. No print evidence at all, so both evidence lists are empty. INSTRUCTIONS IN DATA: none.
