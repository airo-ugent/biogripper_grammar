---
id: blk_beetle_wing_over_centre_self_locking
name: Beetle wing over-centre self-locking joint
organism: Cyrtotrachelus buqueti (bamboo weevil beetle)
structure: The membranous hind wing is folded into cells joined in series by flexural
  deployment joints, and it is stowed and released under rigid elytra that the beetle
  also flaps.
function: The joints unfold one after another, passively driven by the flapping forces,
  and once the wing is fully expanded the unfolding joint self-locks, turning the
  membrane into a braced panel that flaps with the elytra and produces aerodynamic
  force in its own right.
mechanism: Each hinge rotates until its crease passes the neutral axis, and the compliant
  ligament then buckles into a second stable state that braces the joint against further
  rotation - an over-centre latch held at full extension with no actuator and no muscle
  tension. Locking is distributed joint by joint along the chain, driven only by motion
  at the root. Release means pushing the whole chain back through the same over-centre
  path.
bio_scale_mm:
- 20.0
- 40.0
print_scale_mm:
- 40.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: number of deployment joints
  min: null
  max: null
  unit: count
  note: Abstract says 'a series of deployment joints' but gives no count
- name: lock state
  min: 0
  max: 1
  unit: binary
  note: 0 = folded and compliant, 1 = flat and self-locked; lock engages only at full
    expansion (Li & Yu 2022)
- name: over-centre offset
  min: 1
  max: 5
  unit: mm
  note: 'Proposal for a printed toggle hinge: how far the crease line sits past the
    hinge axis'
- name: ligament width
  min: 0.8
  max: 2.5
  unit: mm
  note: 'Proposal: monolithic TPU living hinge thin enough to buckle into the braced
    state'
- name: deployed span
  min: 40
  max: 80
  unit: mm
  note: 'Proposal: a folding scraper/wiping paddle carried folded and snapped rigid
    in front of the gripper'
- name: flapping amplitude / angle of attack
  min: null
  max: null
  unit: deg
  note: Measured in the paper via high-speed cameras and DLT, with a double figure-eight
    trajectory, but no values in the abstract
references:
- doi: 10.1049/nbt2.12095
  arxiv: null
  title: Functional characteristics of the rigid elytra in a bamboo weevil beetle
    Cyrtotrachelus buqueti
  year: 2022
  resolved: true
tags:
- lock
- reach
- wipe
confidence: 0.6
status: verified
restricted: false
notes: 'Abstract-only hit (no text_file), so this card rests on one sentence: ''when
  the hind wings are fully expanded, the unfolding joint realises self-locking''.
  The over-centre/buckling-brace reading is my mechanical interpretation, not the
  authors'' stated mechanism - flagged as the main doubt. No dimensions of any kind
  in the abstract, so bio_scale_mm [20, 40] mm is an estimate for a large weevil''s
  elytron/hindwing and the parameter values above are proposals, not source data.
  Value for the library: a brick that is floppy while stowed and rigid-locked when
  deployed, driven by jaw closure alone. No printed version in this source; overlap
  with tip_bistable is partial (both second stable states) but here the lock is a
  hinge, not a shell.'
provenance:
  query: beetle elytra locking microstructure
  seed: s021
  source: openalex
  worker: s021
  batch: 1
---

# Beetle wing over-centre self-locking joint

Organism: Cyrtotrachelus buqueti (bamboo weevil beetle).

Structure. The membranous hind wing is folded into cells joined in series by flexural deployment joints, and it is stowed and released under rigid elytra that the beetle also flaps.

Function. The joints unfold one after another, passively driven by the flapping forces, and once the wing is fully expanded the unfolding joint self-locks, turning the membrane into a braced panel that flaps with the elytra and produces aerodynamic force in its own right.

Mechanism. Each hinge rotates until its crease passes the neutral axis, and the compliant ligament then buckles into a second stable state that braces the joint against further rotation - an over-centre latch held at full extension with no actuator and no muscle tension. Locking is distributed joint by joint along the chain, driven only by motion at the root. Release means pushing the whole chain back through the same over-centre path.

Scale: organism 20 to 40 mm; proposed brick 40 to 80 mm.

References:
- Functional characteristics of the rigid elytra in a bamboo weevil beetle Cyrtotrachelus buqueti (2022), doi:10.1049/nbt2.12095

Notes. Abstract-only hit (no text_file), so this card rests on one sentence: 'when the hind wings are fully expanded, the unfolding joint realises self-locking'. The over-centre/buckling-brace reading is my mechanical interpretation, not the authors' stated mechanism - flagged as the main doubt. No dimensions of any kind in the abstract, so bio_scale_mm [20, 40] mm is an estimate for a large weevil's elytron/hindwing and the parameter values above are proposals, not source data. Value for the library: a brick that is floppy while stowed and rigid-locked when deployed, driven by jaw closure alone. No printed version in this source; overlap with tip_bistable is partial (both second stable states) but here the lock is a hinge, not a shell.
