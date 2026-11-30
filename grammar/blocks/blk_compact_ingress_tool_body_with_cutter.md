---
id: blk_compact_ingress_tool_body_with_cutter
name: Compact ingress tool body with cutter
organism: None reported (greenhouse tomato harvesting end-effector; the handled object
  is Solanum lycopersicum, cultivated tomato)
structure: A wrist-mounted, eye-in-hand tool whose body is a compact additively manufactured
  shell carrying a cutter at its tip, modelled in CAD and printed for rapid iteration,
  assembled to a four-degree-of-freedom arm with a co-located RGB-D camera. The abstract
  names no material, nozzle or geometry detail.
function: It enters a dense cluster of fruit at varying ripeness, stabilises delicate
  bruise-prone skin, and performs a clean detachment without dragging the neighbours.
  The abstract identifies the end-effector as the dominant failure element precisely
  because it is the only part that must pass through the gap.
mechanism: 'A small outer envelope minimises the clearance needed for ingress, so
  the tool can reach into a tight cluster; low contact pressure and a short dwell
  at peak load keep the fruit skin undamaged while the tool is inside the gap. Detachment
  is done by a cutter within that envelope rather than by pull-out, so surrounding
  fruit are not loaded. Reported evaluation is early: clean mechanical fits in the
  printed assembly and no unintended actuation.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Compact tool body for a wrist-mounted tomato-harvesting end-effector, 3D printed
  / fabricated additively, filament or resin process not stated, Sengaphone et al.
  2025
actuation:
- passive
- host_jaw
- other
parameters:
- name: maximum ingress envelope diameter
  min: null
  max: null
  unit: mm
  note: the load-bearing parameter of the card (the tool must fit the cluster gap);
    the abstract says only 'compact'
- name: entry nose taper half-angle
  min: null
  max: null
  unit: deg
  note: not reported; drives wedging force on ingress, to be taken from the full text
    or a CAD read
- name: envelope length ahead of the cutter
  min: null
  max: null
  unit: mm
  note: not reported; sets reach depth into the cluster
- name: peak contact pressure ceiling
  min: null
  max: null
  unit: kPa
  note: '''low contact pressures'' is a stated design target with no number'
- name: dwell time at peak load
  min: null
  max: null
  unit: s
  note: '''short dwell at peak load'' is a stated design target with no number'
references:
- doi: 10.1109/hnicem69498.2025.11569173
  arxiv: null
  title: Design and Fabrication of an End Effector for Automated Tomato Harvesting
  year: 2025
  resolved: true
tags:
- reach
- grasp
- capture
confidence: 0.35
status: verified
restricted: false
notes: 'Overlap: same ingress geometry as blk_crevice_wedging_tapered_probe_tip and
  blk_follow_the_leader_telescoping_gap_entry, and the same tool-on-a-slender-body
  idea as blk_sponge_tool_sheath_on_tapered_probe; the cutter lip also touches tip_nail_scoop.
  Its only new content is that a printed narrow-ingress body was actually built and
  fitted, which is what this class''s yield target asks for, so keep it as a corroborating
  print reference, not a new brick. No oa_url, IEEE conference paper, likely paywalled:
  dimensions, material and print settings are unreachable from this seed and the card
  is parameter-empty as a result. bio_scale_mm is [0,0] (no organism, no reported
  size); print_scale_mm 60-120 mm is my proposal for a tapered finger/tool shell on
  a cobot gripper. ''other'' in actuation is the cutter drive, which the abstract
  implies (it reports preventing unintended actuation) without naming it. Confidence
  is capped by the absence of any measurement, not by doubt about printability.'
provenance:
  query: corner cleaning robot end effector
  seed: c008
  source: s2
  worker: c008
  batch: 2
---

# Compact ingress tool body with cutter

Organism: None reported (greenhouse tomato harvesting end-effector; the handled object is Solanum lycopersicum, cultivated tomato).

Structure. A wrist-mounted, eye-in-hand tool whose body is a compact additively manufactured shell carrying a cutter at its tip, modelled in CAD and printed for rapid iteration, assembled to a four-degree-of-freedom arm with a co-located RGB-D camera. The abstract names no material, nozzle or geometry detail.

Function. It enters a dense cluster of fruit at varying ripeness, stabilises delicate bruise-prone skin, and performs a clean detachment without dragging the neighbours. The abstract identifies the end-effector as the dominant failure element precisely because it is the only part that must pass through the gap.

Mechanism. A small outer envelope minimises the clearance needed for ingress, so the tool can reach into a tight cluster; low contact pressure and a short dwell at peak load keep the fruit skin undamaged while the tool is inside the gap. Detachment is done by a cutter within that envelope rather than by pull-out, so surrounding fruit are not loaded. Reported evaluation is early: clean mechanical fits in the printed assembly and no unintended actuation.

Scale: organism 0 to 0 mm; proposed brick 60 to 120 mm.

Other print evidence (not FDM):
- Compact tool body for a wrist-mounted tomato-harvesting end-effector, 3D printed / fabricated additively, filament or resin process not stated, Sengaphone et al. 2025

References:
- Design and Fabrication of an End Effector for Automated Tomato Harvesting (2025), doi:10.1109/hnicem69498.2025.11569173

Notes. Overlap: same ingress geometry as blk_crevice_wedging_tapered_probe_tip and blk_follow_the_leader_telescoping_gap_entry, and the same tool-on-a-slender-body idea as blk_sponge_tool_sheath_on_tapered_probe; the cutter lip also touches tip_nail_scoop. Its only new content is that a printed narrow-ingress body was actually built and fitted, which is what this class's yield target asks for, so keep it as a corroborating print reference, not a new brick. No oa_url, IEEE conference paper, likely paywalled: dimensions, material and print settings are unreachable from this seed and the card is parameter-empty as a result. bio_scale_mm is [0,0] (no organism, no reported size); print_scale_mm 60-120 mm is my proposal for a tapered finger/tool shell on a cobot gripper. 'other' in actuation is the cutter drive, which the abstract implies (it reports preventing unintended actuation) without naming it. Confidence is capped by the absence of any measurement, not by doubt about printability.
