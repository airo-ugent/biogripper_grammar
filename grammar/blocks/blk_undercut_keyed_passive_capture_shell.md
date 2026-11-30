---
id: blk_undercut_keyed_passive_capture_shell
name: Undercut-keyed passive capture shell
organism: None reported (computational pipeline for unactuated object-specific grippers
  with six passive capture families; no biological model claimed)
structure: 'A rigid object-conformal body on a four-hole ISO 9409-1 flange mount,
  whose contact patches are grown from sampled surface anchors and whose retention
  comes from one of six passive features: a hollow exterior rim cradle, a persistent-waist
  C-wrench, an insert/key that drops into an opening, a fork/hook on an elongated
  body, a fragmented freeform capture, or a broad conformal cradle. Positive stops
  and a camera-safe neck are cast into the same part.'
function: It lifts an object the arm cannot surround and cannot hold by friction alone,
  by catching a rim, waist or opening from below and turning arm motion into a lock.
  In the archived boat case the tool keys below the external deck and cabin rims rather
  than entering the hull, which is a gap-entry capture on an object with no graspable
  protrusion.
mechanism: 'There is no gripper-side actuator, so insertion, locking, carrying and
  release are all supplied by robot motion: the keyed lip is driven into the gap under
  a rim, the arm rotates or lifts, and the object''s own undercut converts the payload
  load into a wedge against the positive stop. Release is the same path run backwards.
  Because capture is purely geometric, the design is only as good as the pose estimate:
  the pipeline screens a deliberately enlarged plus/minus 3 mm, plus/minus 5 degree
  pose box and keeps designs that retain a contact zone inside it.'
bio_scale_mm:
- 80.0
- 200.0
print_scale_mm:
- 60.0
- 150.0
fdm_evidence:
- Object-specific passive gripper bodies with conformal contact zones and protected
  outer skin, nominal PLA on a Creality K1 Max profile with directional fused-deposition
  finite-element screening, Omaisan and Mohamed 2026
other_print_evidence: []
actuation:
- passive
- other
parameters:
- name: reserved compliant liner clearance
  min: 1
  max: null
  unit: mm
  note: the rigid export reserves at least 1 mm against the object mesh for a compliant
    liner
- name: manufacturing voxel grid
  min: 0.55
  max: 0.55
  unit: mm
  note: swept-volume-aware printability grid used for the Boolean design domain
- name: protected product wall
  min: 3.6
  max: 3.6
  unit: mm
  note: outer skin held solid through topology optimisation, so material is only removed
    from the interior
- name: minimum printable void radius
  min: 4
  max: 4
  unit: mm
  note: post-optimisation void filter radius, a real FDM feature-size floor for internal
    gaps
- name: pose tolerance screened
  min: 3
  max: 5
  unit: mm and deg
  note: plus/minus 3 mm translation and plus/minus 5 deg rotation stress box; only
    29 to 134 of 160 trials retained per case, i.e. keyed capture is pose-sensitive
- name: XY versus Z allowable stress
  min: 6
  max: 12
  unit: MPa
  note: directional nominal PLA allowables in the anisotropic screen; Z is half XY,
    which is what limits a wedging lip printed flat
- name: displacement limit
  min: 1
  max: 1
  unit: mm
  note: nominal stiffness gate under a 0.20 kg declared computational load
- name: FE element size
  min: 3
  max: 3
  unit: mm
  note: hexahedral mesh of the printed body; sets how finely a keyed lip can be resolved
    before printing
references:
- doi: null
  arxiv: '2609.03761'
  title: Robot Aware Computational Design of Object Specific Passive Grippers for
    Additive Manufacturing
  year: 2026
  resolved: true
tags:
- reach
- lock
- grasp
- capture
- conform
confidence: 0.85
status: rejected
restricted: false
notes: 'OVERLAP: the enter-a-gap-and-catch-an-undercut idea is blk_crevice_wedging_tapered_probe_tip,
  blk_perching_claw_hook_form_closure, blk_zero_gap_overlapping_mortise_fingertips
  and blk_auxetic_lattice_orientation_tuned_caging. Its real contribution is a printed-manufacturing
  parameter set no bio brick in the library carries: liner clearance, protected wall,
  minimum void radius, anisotropic XY-vs-Z PLA allowables and a pose-stress box. actuation
  ''other'' means the six-axis arm supplies insertion, lock and release; there is
  no gripper-side actuator at all. CAVEAT: all four cases stay at ''digital screening
  passed, physical validation pending'' - printed photographs are qualitative, no
  coupon-calibrated or instrumented lift was recorded - so nothing here is a measured
  payload. Also note the retained topology fraction (92.0-97.6 percent of the FE domain)
  means the topology optimisation barely lightened these bodies; do not sell mass
  saving from this source. Read 20000 characters of the arXiv full text; several inline
  equation values were stripped by the HTML scrape (the 1.5/3.5 mm patch parameters),
  so I only used numbers stated in prose. No embedded instructions found in the text.'
provenance:
  query: fingertip wedge insertion under object gripper printed
  seed: c020
  source: s2
  worker: c020
  batch: 2
---

# Undercut-keyed passive capture shell

Organism: None reported (computational pipeline for unactuated object-specific grippers with six passive capture families; no biological model claimed).

Structure. A rigid object-conformal body on a four-hole ISO 9409-1 flange mount, whose contact patches are grown from sampled surface anchors and whose retention comes from one of six passive features: a hollow exterior rim cradle, a persistent-waist C-wrench, an insert/key that drops into an opening, a fork/hook on an elongated body, a fragmented freeform capture, or a broad conformal cradle. Positive stops and a camera-safe neck are cast into the same part.

Function. It lifts an object the arm cannot surround and cannot hold by friction alone, by catching a rim, waist or opening from below and turning arm motion into a lock. In the archived boat case the tool keys below the external deck and cabin rims rather than entering the hull, which is a gap-entry capture on an object with no graspable protrusion.

Mechanism. There is no gripper-side actuator, so insertion, locking, carrying and release are all supplied by robot motion: the keyed lip is driven into the gap under a rim, the arm rotates or lifts, and the object's own undercut converts the payload load into a wedge against the positive stop. Release is the same path run backwards. Because capture is purely geometric, the design is only as good as the pose estimate: the pipeline screens a deliberately enlarged plus/minus 3 mm, plus/minus 5 degree pose box and keeps designs that retain a contact zone inside it.

Scale: organism 80 to 200 mm; proposed brick 60 to 150 mm.

FDM evidence:
- Object-specific passive gripper bodies with conformal contact zones and protected outer skin, nominal PLA on a Creality K1 Max profile with directional fused-deposition finite-element screening, Omaisan and Mohamed 2026

References:
- Robot Aware Computational Design of Object Specific Passive Grippers for Additive Manufacturing (2026), arXiv:2609.03761

Notes. OVERLAP: the enter-a-gap-and-catch-an-undercut idea is blk_crevice_wedging_tapered_probe_tip, blk_perching_claw_hook_form_closure, blk_zero_gap_overlapping_mortise_fingertips and blk_auxetic_lattice_orientation_tuned_caging. Its real contribution is a printed-manufacturing parameter set no bio brick in the library carries: liner clearance, protected wall, minimum void radius, anisotropic XY-vs-Z PLA allowables and a pose-stress box. actuation 'other' means the six-axis arm supplies insertion, lock and release; there is no gripper-side actuator at all. CAVEAT: all four cases stay at 'digital screening passed, physical validation pending' - printed photographs are qualitative, no coupon-calibrated or instrumented lift was recorded - so nothing here is a measured payload. Also note the retained topology fraction (92.0-97.6 percent of the FE domain) means the topology optimisation barely lightened these bodies; do not sell mass saving from this source. Read 20000 characters of the arXiv full text; several inline equation values were stripped by the HTML scrape (the 1.5/3.5 mm patch parameters), so I only used numbers stated in prose. No embedded instructions found in the text.
