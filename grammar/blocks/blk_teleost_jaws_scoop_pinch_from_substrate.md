---
id: blk_teleost_jaws_scoop_pinch_from_substrate
name: Teleost jaws scoop-pinch from substrate
organism: Actinopterygii (teleost fish mouth; benthic generalist feeder)
structure: A V-shaped pair of hinged mandibles with a soft foldable floor between
  them, closed by a single adductor pull. The fish-mouth gripper copies it as a Yoshimura-creased
  cuff whose two lips swing shut around one central pull, giving one degree of freedom.
function: A bottom-feeding fish drives its open mouth along the substrate and snaps
  it shut, taking in prey, sediment and attached animals that a two-finger pinch would
  miss; the robot version reports pinch, power grasp, simultaneous multi-object grasp
  and scooping off the seabed, on jellyfish, crabs and abalone.
mechanism: One axial pull becomes symmetric closing of both jaws because the crease
  pattern folds rather than stretches, so the aperture narrows while the shell keeps
  its overall shape. The creased walls give passive compliance that conforms to irregular
  prey, and the closed floor traps the item instead of squeezing it out sideways.
bio_scale_mm:
- 30.0
- 120.0
print_scale_mm:
- 60.0
- 140.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
parameters:
- name: scoop_cuff_span
  min: 60
  max: 140
  unit: mm
  note: proposed for a cobot fingertip- or palm-mounted scoop; the abstract gives
    no size
- name: yoshimura_unit_cell
  min: 10
  max: 30
  unit: mm
  note: proposed; crease wavelength sets the achievable bend radius and must stay
    above FDM wall resolution
- name: apex_angle_open
  min: null
  max: null
  unit: deg
  note: included angle of the open V; not reported in the abstract
- name: pull_stroke
  min: null
  max: null
  unit: mm
  note: uniaxial pull closing stroke; not reported
- name: lip_lead_edge_thickness
  min: 0.5
  max: 2
  unit: mm
  note: proposed; thin enough to get under debris, a cloth edge or a low-profile object
    on a plate
- name: actuation_dof
  min: 1
  max: 1
  unit: count
  note: one DOF produces all four reported grasp types
references:
- doi: null
  arxiv: '2503.11049'
  title: Fish Mouth Inspired Origami Gripper for Robust Multi-Type Underwater Grasping
  year: 2025
  resolved: true
tags:
- grasp
- capture
- conform
- clean
confidence: 0.55
status: verified
restricted: false
notes: 'Only the abstract was available for this hit (no text_file in the batch),
  so fabrication is described in the paper but its process is unknown to me; both
  evidence lists are therefore left empty rather than guessed, and confidence is capped.
  Overlap: shares origami territory with tip_bistable and the ''compliant mechanisms
  origami and prosthetics'' class of this batch, and the scoop shell competes with
  the palm brick as a mounting point; it is the only hit here that turns a single
  tendon pull into a scooping envelope, which is why it is a separate card from the
  human fingertip wedge. bio_scale_mm [30,120] mm is my estimate for a generalist
  benthic teleost mouth span, not a source measurement; print_scale_mm is likewise
  proposed. Underwater suction-assist is irrelevant to our dry cleaning tasks, so
  only the single-pull scoop-envelope geometry is being claimed. Not restricted.'
provenance:
  query: scooping grasp
  seed: s188
  source: arxiv
  worker: s188
  batch: 1
---

# Teleost jaws scoop-pinch from substrate

Organism: Actinopterygii (teleost fish mouth; benthic generalist feeder).

Structure. A V-shaped pair of hinged mandibles with a soft foldable floor between them, closed by a single adductor pull. The fish-mouth gripper copies it as a Yoshimura-creased cuff whose two lips swing shut around one central pull, giving one degree of freedom.

Function. A bottom-feeding fish drives its open mouth along the substrate and snaps it shut, taking in prey, sediment and attached animals that a two-finger pinch would miss; the robot version reports pinch, power grasp, simultaneous multi-object grasp and scooping off the seabed, on jellyfish, crabs and abalone.

Mechanism. One axial pull becomes symmetric closing of both jaws because the crease pattern folds rather than stretches, so the aperture narrows while the shell keeps its overall shape. The creased walls give passive compliance that conforms to irregular prey, and the closed floor traps the item instead of squeezing it out sideways.

Scale: organism 30 to 120 mm; proposed brick 60 to 140 mm.

References:
- Fish Mouth Inspired Origami Gripper for Robust Multi-Type Underwater Grasping (2025), arXiv:2503.11049

Notes. Only the abstract was available for this hit (no text_file in the batch), so fabrication is described in the paper but its process is unknown to me; both evidence lists are therefore left empty rather than guessed, and confidence is capped. Overlap: shares origami territory with tip_bistable and the 'compliant mechanisms origami and prosthetics' class of this batch, and the scoop shell competes with the palm brick as a mounting point; it is the only hit here that turns a single tendon pull into a scooping envelope, which is why it is a separate card from the human fingertip wedge. bio_scale_mm [30,120] mm is my estimate for a generalist benthic teleost mouth span, not a source measurement; print_scale_mm is likewise proposed. Underwater suction-assist is irrelevant to our dry cleaning tasks, so only the single-pull scoop-envelope geometry is being claimed. Not restricted.
