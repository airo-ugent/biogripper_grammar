---
id: blk_tendon_shear_then_normal_adhesive_tile
name: Tendon shear-then-normal adhesive tile pair
organism: Gekkonidae (gecko), toe pad that attaches under preferred-direction shear
  and releases by peeling
structure: Two flat adhesive tiles face each other across a narrow gap, joined by
  one Spectra (UHMWPE) wire whose midpoint a separate load tendon pulls; an in-line
  extension spring keeps the link taut and compliance springs sit behind each tile.
  Release tendons tie to tile corners and the set routes around fixed stainless dowel
  pins in a ball-jointed palm.
function: Gives a gripper that sticks to smooth flat or gently curved surfaces to
  perch and to hold or retrieve a payload, holds indefinitely with no power draw,
  and releases without jarring the object. In the source it lets a free-flyer perch
  on ISS walls and capture non-cooperative spinning targets.
mechanism: Pulling the load tendon drags the tiles in shear first and only then loads
  them normal to the surface, which is the load order a directional wedge facing needs
  for full adhesion. Relaxing it and pulling the corner release tendons starts a peel,
  giving near zero-force release. The four tiles form two independent pairs with no
  load sharing, trading combined force for redundancy, and the ball joint absorbs
  about 10 deg of misalignment per axis while six servo tendons lock the joint neutral.
bio_scale_mm:
- 10.0
- 30.0
print_scale_mm:
- 50.0
- 100.0
fdm_evidence: []
other_print_evidence:
- palm, wrist and base assemblies printed in ULTEM, process unstated, plus an identical
  trial unit printed in cheaper unstated material, Cauligi 2020
- 'adhesive tiles: wedge adhesives cast directly onto the front face of 3D-printed
  AlSi10Mg tiles, Cauligi 2020'
actuation:
- tendon
- servo
- passive
parameters:
- name: tile_count
  min: 2
  max: 4
  unit: tiles
  note: two independent opposed pairs, Cauligi 2020
- name: tile_side
  min: 30
  max: 50
  unit: mm
  note: my proposal; no tile dimension reported, 30 mm matches Pang 2021
- name: shear_then_normal_stroke
  min: null
  max: null
  unit: null
  note: load tendon produces shear travel before normal lift; no value reported
- name: wrist_angular_compliance
  min: 10
  max: 10
  unit: deg
  note: built-in ball-joint compliance in all three rotational directions
- name: release_peel_anchors
  min: 1
  max: 4
  unit: corners per tile
  note: release tendons tied to each corner to create a local peeling moment
- name: servo_count
  min: 3
  max: 4
  unit: servos
  note: 2x DS65K load, 1x DS75K shared release, 1x DS75K wrist
- name: link_tendon
  min: null
  max: null
  unit: null
  note: Spectra UHMWPE wire, diameter not reported
- name: reuse_cycles
  min: 30000
  max: 30000
  unit: cycles
  note: wedge adhesive limit quoted by Cauligi 2020
references:
- doi: null
  arxiv: '2009.09151'
  title: Design and Development of a Gecko-Adhesive Gripper for the Astrobee Free-Flying
    Robot
  year: 2020
  resolved: true
tags:
- adhere
- grasp
- capture
- lock
- reach
confidence: 0.7
status: verified
restricted: false
notes: 'Best brick of the seed because the mechanism is a load path, not a microstructure,
  so it prints fully at 5-150 mm in PETG or TPU: compliant tile carrier, one mid-spanned
  load tendon, corner peel tendons, preload springs and dowel routing. print_scale_mm
  [50,100] is my own sizing of a two-tile carrier module for a cobot wrist; the source
  only states that the gripper fits the Astrobee gripper stowage volume. The extraction
  dropped several numerals (per-pair maximum normal force, ball-joint travel in body
  text), so no kPa adhesion pressure is available; values actually reported are 30,000
  cycles, 10 deg compliance, 4 tiles in 2 pairs, 3-4 servos. Cauligi 2020 also rejects
  mushroom-shaped tips because they need high engage and disengage forces, which is
  why a wedge or ridged facing plus this tendon sequence is the pairing to template.
  Overlap: ratchet (blk_resettable_perching_tendon_lock_ratchet) covers tendon-locked
  perching but not shear-then-normal engagement or peel release, which have no brick
  in the library; mount overlaps host_jaw and finger_root. FDM evidence empty - material
  named, process not.'
provenance:
  query: gecko adhesive gripper
  seed: g001
  source: arxiv
  worker: g001
  batch: 4
---

# Tendon shear-then-normal adhesive tile pair

Organism: Gekkonidae (gecko), toe pad that attaches under preferred-direction shear and releases by peeling.

Structure. Two flat adhesive tiles face each other across a narrow gap, joined by one Spectra (UHMWPE) wire whose midpoint a separate load tendon pulls; an in-line extension spring keeps the link taut and compliance springs sit behind each tile. Release tendons tie to tile corners and the set routes around fixed stainless dowel pins in a ball-jointed palm.

Function. Gives a gripper that sticks to smooth flat or gently curved surfaces to perch and to hold or retrieve a payload, holds indefinitely with no power draw, and releases without jarring the object. In the source it lets a free-flyer perch on ISS walls and capture non-cooperative spinning targets.

Mechanism. Pulling the load tendon drags the tiles in shear first and only then loads them normal to the surface, which is the load order a directional wedge facing needs for full adhesion. Relaxing it and pulling the corner release tendons starts a peel, giving near zero-force release. The four tiles form two independent pairs with no load sharing, trading combined force for redundancy, and the ball joint absorbs about 10 deg of misalignment per axis while six servo tendons lock the joint neutral.

Scale: organism 10 to 30 mm; proposed brick 50 to 100 mm.

Other print evidence (not FDM):
- palm, wrist and base assemblies printed in ULTEM, process unstated, plus an identical trial unit printed in cheaper unstated material, Cauligi 2020
- adhesive tiles: wedge adhesives cast directly onto the front face of 3D-printed AlSi10Mg tiles, Cauligi 2020

References:
- Design and Development of a Gecko-Adhesive Gripper for the Astrobee Free-Flying Robot (2020), arXiv:2009.09151

Notes. Best brick of the seed because the mechanism is a load path, not a microstructure, so it prints fully at 5-150 mm in PETG or TPU: compliant tile carrier, one mid-spanned load tendon, corner peel tendons, preload springs and dowel routing. print_scale_mm [50,100] is my own sizing of a two-tile carrier module for a cobot wrist; the source only states that the gripper fits the Astrobee gripper stowage volume. The extraction dropped several numerals (per-pair maximum normal force, ball-joint travel in body text), so no kPa adhesion pressure is available; values actually reported are 30,000 cycles, 10 deg compliance, 4 tiles in 2 pairs, 3-4 servos. Cauligi 2020 also rejects mushroom-shaped tips because they need high engage and disengage forces, which is why a wedge or ridged facing plus this tendon sequence is the pairing to template. Overlap: ratchet (blk_resettable_perching_tendon_lock_ratchet) covers tendon-locked perching but not shear-then-normal engagement or peel release, which have no brick in the library; mount overlaps host_jaw and finger_root. FDM evidence empty - material named, process not.
