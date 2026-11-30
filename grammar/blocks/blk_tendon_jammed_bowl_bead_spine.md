---
id: blk_tendon_jammed_bowl_bead_spine
name: Tendon-jammed bowl-bead spine
organism: None named by the source (stacked bowl-shaped beads on a central tendon);
  the shape reads as a vertebral centrum chain, the same abstraction behind the library's
  Beaded-string jamming joint, and any spine analogy is mine
structure: A column of bowl-shaped beads stacked rim to rim on a tendon that runs
  the length of the arm's centreline, inside a bellows wall printed as one part with
  the rest of the arm. The bellows chambers bend the arm; the bead spine runs through
  them and can be packed tight from either end.
function: 'The arm stays soft and keeps its full range of motion while the spine is
  loose, then becomes a load-bearing column that transmits force straight to the base,
  so the same body can both conform and push. The authors demonstrate it toggling
  a switch, which needs exactly that: reach, then stiffen, then load.'
mechanism: Pulling the central tendon packs the beads so their curved faces nest and
  interlock; the stack stops shearing and the arm gains a direct structural load path
  from tip to base instead of relying on the soft bellows wall. Jamming is therefore
  done mechanically, not by evacuating the actuator, and the paper's payoff is an
  'optimal jamming policy' - a chosen bead-packing state that trades preserved range
  of motion against maximised stiffness rather than going fully rigid. In the sibling
  gripper design the same trick is used as a support-backed granular jamming fingertip
  that is compliant before jamming and gives a direct load path to the manipulator
  tip after.
bio_scale_mm:
- 5.0
- 20.0
print_scale_mm:
- 50.0
- 150.0
fdm_evidence: []
other_print_evidence:
- Monolithic 3D print of a bellows soft pneumatic arm with an integrated tendon-driven
  central spine of bowl-shaped beads; the title states monolithic 3D printing but
  the abstract does not name the process, so it is not claimed as FDM, Yao et al.
  2025
actuation:
- pneumatic
- tendon
- vacuum
parameters:
- name: bead_diameter
  min: 3
  max: 12
  unit: mm
  note: proposal scaled to the arm; the abstract gives no bead size
- name: bead_curvature
  min: null
  max: null
  unit: mm radius
  note: bowl rather than spherical, which is what lets the stack nest and lock; no
    value available to me
- name: beads_per_spine
  min: 8
  max: 40
  unit: count
  note: proposal; more beads give finer curvature and softer unjammed bending
- name: spine_length
  min: 50
  max: 150
  unit: mm
  note: proposal for a probe or finger carried on a cobot wrist
- name: bellows_wall_thickness
  min: 0.8
  max: 1.6
  unit: mm
  note: proposal; must flex for range of motion and hold pressure over the spine
- name: jamming_policy
  min: null
  max: null
  unit: fraction of packed beads
  note: the paper's headline result, quantified only in the full text, which was not
    available to me
references:
- doi: null
  arxiv: '2502.03232'
  title: JAMMit! Monolithic 3D-Printing of a Bead Jamming Soft Pneumatic Arm
  year: 2025
  resolved: true
- doi: null
  arxiv: '2609.29093'
  title: A Support-Enhanced Granular-Jamming Gripper for RL-based Grasping with Continuum
    Manipulators
  year: 2026
  resolved: true
tags:
- stiffen
- lock
- grasp
- reach
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: same family as the promoted jamming_string brick (Beaded-string jamming
  joint) and Compliant-bead jamming hinge. What this adds is (a) NON-spherical, bowl
  beads that nest, (b) jamming by a tensioned tendon rather than vacuum, which is
  the mechanism class we need and needs no pump or airtight print, and (c) an explicit
  range-of-motion versus stiffness jamming policy for a switching task. Printability
  is the strong point - a bead chain and a bellows are routine FDM prints in TPU and
  print-in-place chains are already an established trick - but the source''s own process
  is unstated, so I record no FDM evidence. Both references are abstract-only for
  me (no text_file), hence the null-valued parameters. The 2609.29093 reference is
  included only for the shared ''compliant before jamming, direct load path after
  jamming'' principle with a supported internal structure; it is deliberately not
  carded on its own because the library already carries Pleated-skin rigid-liner jamming
  palm, Conform-then-lock dual-layer jamming palm and Patterned skin for a jamming
  palm, and the abstract gives me no numbers to add.'
provenance:
  query: tendon jamming
  seed: j004
  source: arxiv
  worker: j004
  batch: 3
---

# Tendon-jammed bowl-bead spine

Organism: None named by the source (stacked bowl-shaped beads on a central tendon); the shape reads as a vertebral centrum chain, the same abstraction behind the library's Beaded-string jamming joint, and any spine analogy is mine.

Structure. A column of bowl-shaped beads stacked rim to rim on a tendon that runs the length of the arm's centreline, inside a bellows wall printed as one part with the rest of the arm. The bellows chambers bend the arm; the bead spine runs through them and can be packed tight from either end.

Function. The arm stays soft and keeps its full range of motion while the spine is loose, then becomes a load-bearing column that transmits force straight to the base, so the same body can both conform and push. The authors demonstrate it toggling a switch, which needs exactly that: reach, then stiffen, then load.

Mechanism. Pulling the central tendon packs the beads so their curved faces nest and interlock; the stack stops shearing and the arm gains a direct structural load path from tip to base instead of relying on the soft bellows wall. Jamming is therefore done mechanically, not by evacuating the actuator, and the paper's payoff is an 'optimal jamming policy' - a chosen bead-packing state that trades preserved range of motion against maximised stiffness rather than going fully rigid. In the sibling gripper design the same trick is used as a support-backed granular jamming fingertip that is compliant before jamming and gives a direct load path to the manipulator tip after.

Scale: organism 5 to 20 mm; proposed brick 50 to 150 mm.

Other print evidence (not FDM):
- Monolithic 3D print of a bellows soft pneumatic arm with an integrated tendon-driven central spine of bowl-shaped beads; the title states monolithic 3D printing but the abstract does not name the process, so it is not claimed as FDM, Yao et al. 2025

References:
- JAMMit! Monolithic 3D-Printing of a Bead Jamming Soft Pneumatic Arm (2025), arXiv:2502.03232
- A Support-Enhanced Granular-Jamming Gripper for RL-based Grasping with Continuum Manipulators (2026), arXiv:2609.29093

Notes. Overlap: same family as the promoted jamming_string brick (Beaded-string jamming joint) and Compliant-bead jamming hinge. What this adds is (a) NON-spherical, bowl beads that nest, (b) jamming by a tensioned tendon rather than vacuum, which is the mechanism class we need and needs no pump or airtight print, and (c) an explicit range-of-motion versus stiffness jamming policy for a switching task. Printability is the strong point - a bead chain and a bellows are routine FDM prints in TPU and print-in-place chains are already an established trick - but the source's own process is unstated, so I record no FDM evidence. Both references are abstract-only for me (no text_file), hence the null-valued parameters. The 2609.29093 reference is included only for the shared 'compliant before jamming, direct load path after jamming' principle with a supported internal structure; it is deliberately not carded on its own because the library already carries Pleated-skin rigid-liner jamming palm, Conform-then-lock dual-layer jamming palm and Patterned skin for a jamming palm, and the abstract gives me no numbers to add.
