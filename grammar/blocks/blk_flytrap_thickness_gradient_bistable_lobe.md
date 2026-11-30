---
id: blk_flytrap_thickness_gradient_bistable_lobe
name: Flytrap thickness-gradient bistable lobe
organism: Dionaea muscipula (Venus flytrap)
structure: Two hinged lobes with biaxial curvature and a wall thickness that varies
  across the lobe (thicker along the midrib and hinge, thinner over the lamina), pre-stressed
  by growth and held concave toward the prey in the open state.
function: Keeps the trap cocked in a low-energy concave state and, after two consecutive
  trigger-hair touches, throws both lobes convex within 100-500 ms so the prey is
  caught, after which the cage closes for digestion.
mechanism: Turgor changes load the lobes slowly into the metastable concave state
  while pre-stress stores elastic energy; once the trigger threshold is crossed the
  stored energy is released and the biaxial curvature inverts by snap-through. Both
  curvature signs are stable, so the lobe is a bistable shell, and the thickness gradient
  plus the length-to-width and thickness ratios decide which states exist, how stiff
  each state is and how much energy trips the switch.
bio_scale_mm:
- 10.0
- 35.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Two 3D-printed bistable lobe actuators - one reproducing the simulated flytrap-leaf
  geometry, one designed in CAD - both showing concave-convex bi-stability and snap
  closure; filament vs resin not stated, Wermelink et al. 2025
actuation:
- passive
- hydraulic
- pneumatic
- tendon
parameters:
- name: lobe span
  min: 20
  max: 60
  unit: mm
  note: proposed printed fingertip lobe; the biological lobe size is not reported
    in the abstract
- name: midrib thickness
  min: 1.6
  max: 4.0
  unit: mm
  note: proposed thick zone; source identifies the thickness gradient as a key transferred
    characteristic
- name: lamina thickness
  min: 0.6
  max: 1.6
  unit: mm
  note: proposed thin zone
- name: midrib-to-lamina thickness ratio
  min: 1.5
  max: 5
  unit: '-'
  note: proposed from the source's thickness-gradient design variable
- name: lobe length-to-width ratio
  min: 1.0
  max: 2.5
  unit: '-'
  note: proposed; the source lists dimensional ratios as the geometry it transfers
- name: open-state curvature radius
  min: 10
  max: 50
  unit: mm
  note: proposed; sets the concave open state that snaps to convex
- name: hinge width
  min: 3
  max: 15
  unit: mm
  note: proposed; the lobe-to-lobe flexure line
- name: snap closure time
  min: 0.1
  max: 0.5
  unit: s
  note: 'source: the biological trap catches prey 100-500 ms after triggering'
references:
- doi: 10.1007/978-3-032-07448-5_16
  arxiv: '2511.01350'
  title: 'Model to Model: Understanding the Venus Flytrap Snapping Mechanism and Transferring
    it to a 3D-printed Bistable Soft Robotic Demonstrator'
  year: 2025
  resolved: true
tags:
- grasp
- capture
- lock
- conform
confidence: 0.65
status: verified
restricted: false
notes: Deliberate duplicate-mechanism card. It overlaps blk_venus_flytrap_bistable_snapping_lobe,
  blk_flytrap_lobe_thickness_gradient_snap and the promoted blk_venus_flytrap (brick
  tip_bistable), and is kept only because it adds a 2025 reference that actually built
  two bistable lobes - one from the simulated leaf geometry, one CAD-designed - and
  confirms the two transferable design variables (dimensional ratios and the thickness
  gradient) plus the 100-500 ms closure window and the two-touch trigger rule. The
  abstract says only '3D-printed', so per the process rule the evidence sits in other_print_evidence
  and nothing in fdm_evidence, even though an FDM printer is plausible; a 0.6 confidence
  on FDM rests on that unconfirmed step. bio_scale_mm [10, 35] mm is my estimate for
  a mature trap lobe, NOT a figure from the source, which reports timings and not
  sizes. No text_file was listed for this hit, so abstract only.
provenance:
  query: bistable soft gripper
  seed: j006
  source: arxiv
  worker: j006
  batch: 3
---

# Flytrap thickness-gradient bistable lobe

Organism: Dionaea muscipula (Venus flytrap).

Structure. Two hinged lobes with biaxial curvature and a wall thickness that varies across the lobe (thicker along the midrib and hinge, thinner over the lamina), pre-stressed by growth and held concave toward the prey in the open state.

Function. Keeps the trap cocked in a low-energy concave state and, after two consecutive trigger-hair touches, throws both lobes convex within 100-500 ms so the prey is caught, after which the cage closes for digestion.

Mechanism. Turgor changes load the lobes slowly into the metastable concave state while pre-stress stores elastic energy; once the trigger threshold is crossed the stored energy is released and the biaxial curvature inverts by snap-through. Both curvature signs are stable, so the lobe is a bistable shell, and the thickness gradient plus the length-to-width and thickness ratios decide which states exist, how stiff each state is and how much energy trips the switch.

Scale: organism 10 to 35 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- Two 3D-printed bistable lobe actuators - one reproducing the simulated flytrap-leaf geometry, one designed in CAD - both showing concave-convex bi-stability and snap closure; filament vs resin not stated, Wermelink et al. 2025

References:
- Model to Model: Understanding the Venus Flytrap Snapping Mechanism and Transferring it to a 3D-printed Bistable Soft Robotic Demonstrator (2025), doi:10.1007/978-3-032-07448-5_16

Notes. Deliberate duplicate-mechanism card. It overlaps blk_venus_flytrap_bistable_snapping_lobe, blk_flytrap_lobe_thickness_gradient_snap and the promoted blk_venus_flytrap (brick tip_bistable), and is kept only because it adds a 2025 reference that actually built two bistable lobes - one from the simulated leaf geometry, one CAD-designed - and confirms the two transferable design variables (dimensional ratios and the thickness gradient) plus the 100-500 ms closure window and the two-touch trigger rule. The abstract says only '3D-printed', so per the process rule the evidence sits in other_print_evidence and nothing in fdm_evidence, even though an FDM printer is plausible; a 0.6 confidence on FDM rests on that unconfirmed step. bio_scale_mm [10, 35] mm is my estimate for a mature trap lobe, NOT a figure from the source, which reports timings and not sizes. No text_file was listed for this hit, so abstract only.
