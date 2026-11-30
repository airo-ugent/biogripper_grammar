---
id: blk_chameleon_tongue_tip_gel_adhesion
name: Chameleon tongue tip gel adhesion
organism: Chamaeleonidae (chameleon), tongue tip pad (the swollen capture surface)
structure: A soft, wetted club-shaped pad at the tongue tip that presents a large
  conformal contact to whatever it hits; the robotic copies glue a viscoelastic pad
  (polyisobutylene gel, or a class of adhesive gels) onto a flat top plate at the
  end of a soft manipulator.
function: Stops and holds the prey on impact without any puncture, clamp or suction,
  then lets go gently so a delicate object (a leaf, a balloon inside a tube) survives
  the transfer.
mechanism: 'Capture is by dissipative soft contact: the viscoelastic layer conforms
  to roughness and curvature, and its viscous loss bleeds off the impact energy so
  the pad stays on the surface. Release needs only a mild peel or a small back-force,
  so the same interface is strong on attach and cheap on detach; the reported gels
  also reconcile interfacial adhesion against bulk cohesion, and are recyclable over
  a broad temperature range.'
bio_scale_mm:
- 4.0
- 15.0
print_scale_mm:
- 12.0
- 45.0
fdm_evidence: []
other_print_evidence:
- viscoelastic polyisobutylene gel pads attached to the manipulator tip, gel not printed
  (process unstated), Chen 2020
actuation:
- passive
- host_jaw
parameters:
- name: tip_pad_diameter_mm
  min: 8
  max: 40
  unit: mm
  note: proposed for a fingertip pad; the sources give no pad dimensions
- name: gel_layer_thickness_mm
  min: 1
  max: 6
  unit: mm
  note: not reported; thickness governs the viscoelastic loss volume
- name: captured_mass_g
  min: 0.2
  max: 6.19
  unit: g
  note: 0.20 g leaf, 0.91 g balloon in a tube, 6.19 g slice of dried tofu (Chen 2020)
- name: impact_velocity_m_s
  min: 0.5
  max: 5.7
  unit: m/s
  note: upper bound is the reported tip speed of the shooting manipulator (Chen 2020);
    lower bound proposed
- name: pad_retention_overhang_mm
  min: 0.3
  max: 1.0
  unit: mm
  note: proposed printed lip/step that traps a cast gel disc in a printed pocket;
    not from source
- name: conformable_substrate_variety
  min: null
  max: null
  unit: null
  note: '''diverse substrates with varied surfaces, shapes and sizes'', no roughness
    or curvature values given (Wang 2020)'
- name: release_condition
  min: null
  max: null
  unit: null
  note: '''release objects under mild conditions'', value not reported (Wang 2020)'
- name: adhesion_recyclability
  min: null
  max: null
  unit: null
  note: remarkable recyclability, broad temperature tolerance and long-term stability
    claimed without numbers (Wang 2020)
references:
- doi: 10.1109/lra.2020.3005128
  arxiv: null
  title: A Chameleon Tongue Inspired Shooting Manipulator With Vision-Based Localization
    and Preying
  year: 2020
  resolved: true
- doi: 10.1016/j.cclet.2019.05.018
  arxiv: null
  title: Adhesives to empower a manipulator inspired by the chameleon tongue
  year: 2020
  resolved: true
tags:
- capture
- adhere
- grasp
- conform
confidence: 0.35
status: verified
restricted: false
notes: 'Measured values reported: 0.20 g leaf, 6.19 g dried-tofu slice and 0.91 g
  balloon captured inside a tube, with the carrier reaching 52 cm at 5.7 m/s (Chen
  2020); Wang 2020 gives no numbers in the abstract, only recyclability, broad temperature
  tolerance, long-term stability and an adhesion-versus-cohesion reconciliation method.
  No adhesion pressure in kPa and no friction coefficient is reported by either source.
  bio_scale_mm [4, 15] is a derived estimate for the tongue-tip club - no source reports
  mm. print_scale_mm [12, 45] matches the library''s fingertip pad spans (pad_plain/pad_core
  length 8-30 mm, up to a full fingertip). Overlap: sits beside pad_plain and pad_core
  (both soft pad bodies, compliance-based) and belongs to this batch''s ''adhesion
  and friction without vacuum'' class, but it fails that class''s FDM-evidence requirement,
  so it is filed here as a reptile mechanism instead. FDM doubt driving confidence
  0.35: a printed TPU face is elastic, not viscoelastic, so it will not reproduce
  PIB tack; the honest printed brick is a hard PETG/PLA retainer with a replaceable
  cast gel disc, a mount for somebody else''s chemistry rather than the mechanism
  itself.'
provenance:
  query: chameleon tongue inspired gripper
  seed: c010
  source: s2
  worker: c010
  batch: 4
---

# Chameleon tongue tip gel adhesion

Organism: Chamaeleonidae (chameleon), tongue tip pad (the swollen capture surface).

Structure. A soft, wetted club-shaped pad at the tongue tip that presents a large conformal contact to whatever it hits; the robotic copies glue a viscoelastic pad (polyisobutylene gel, or a class of adhesive gels) onto a flat top plate at the end of a soft manipulator.

Function. Stops and holds the prey on impact without any puncture, clamp or suction, then lets go gently so a delicate object (a leaf, a balloon inside a tube) survives the transfer.

Mechanism. Capture is by dissipative soft contact: the viscoelastic layer conforms to roughness and curvature, and its viscous loss bleeds off the impact energy so the pad stays on the surface. Release needs only a mild peel or a small back-force, so the same interface is strong on attach and cheap on detach; the reported gels also reconcile interfacial adhesion against bulk cohesion, and are recyclable over a broad temperature range.

Scale: organism 4 to 15 mm; proposed brick 12 to 45 mm.

Other print evidence (not FDM):
- viscoelastic polyisobutylene gel pads attached to the manipulator tip, gel not printed (process unstated), Chen 2020

References:
- A Chameleon Tongue Inspired Shooting Manipulator With Vision-Based Localization and Preying (2020), doi:10.1109/lra.2020.3005128
- Adhesives to empower a manipulator inspired by the chameleon tongue (2020), doi:10.1016/j.cclet.2019.05.018

Notes. Measured values reported: 0.20 g leaf, 6.19 g dried-tofu slice and 0.91 g balloon captured inside a tube, with the carrier reaching 52 cm at 5.7 m/s (Chen 2020); Wang 2020 gives no numbers in the abstract, only recyclability, broad temperature tolerance, long-term stability and an adhesion-versus-cohesion reconciliation method. No adhesion pressure in kPa and no friction coefficient is reported by either source. bio_scale_mm [4, 15] is a derived estimate for the tongue-tip club - no source reports mm. print_scale_mm [12, 45] matches the library's fingertip pad spans (pad_plain/pad_core length 8-30 mm, up to a full fingertip). Overlap: sits beside pad_plain and pad_core (both soft pad bodies, compliance-based) and belongs to this batch's 'adhesion and friction without vacuum' class, but it fails that class's FDM-evidence requirement, so it is filed here as a reptile mechanism instead. FDM doubt driving confidence 0.35: a printed TPU face is elastic, not viscoelastic, so it will not reproduce PIB tack; the honest printed brick is a hard PETG/PLA retainer with a replaceable cast gel disc, a mount for somebody else's chemistry rather than the mechanism itself.
