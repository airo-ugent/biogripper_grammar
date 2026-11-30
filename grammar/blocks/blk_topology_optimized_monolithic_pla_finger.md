---
id: blk_topology_optimized_monolithic_pla_finger
name: Topology-optimized monolithic PLA finger
organism: None (SIMP topology-optimized compliant finger; no biological model in the
  source)
structure: A single printed PLA finger whose organic material layout comes from 3D
  topology optimization maximizing tip output displacement, mated to weight-minimized
  rigid supports, assembled in 2-, 3-, and 4-finger grippers on an ABB IRB-120.
function: Replaces articulated fingers with a jointless printed part that adapts to
  varied object geometries and surface textures while carrying kilogram-class loads.
mechanism: SIMP/MMA optimization carves low-strain-energy material away, leaving compliant
  hinge paths inside the monolithic body; compliance makes gripping force build gradually
  with object shape, while the optimized supports keep the reaction structure stiff
  and light.
bio_scale_mm:
- 80.0
- 150.0
print_scale_mm:
- 80.0
- 150.0
fdm_evidence: []
other_print_evidence:
- Monolithic PLA compliant fingers and support structures fabricated via additive
  manufacturing, 2/3/4-finger grippers (process family not stated in the fetched text),
  Lopez 2026
actuation:
- passive
- host_jaw
parameters:
- name: payload by finger count
  min: 1.5
  max: 2.7
  unit: kg
  note: 1.5 / 2.2 / 2.7 kg for 2 / 3 / 4 fingers
- name: finger count
  min: 2
  max: 4
  unit: count
  note: same optimized finger module repeated around a hub
- name: optimization objective
  min: null
  max: null
  unit: null
  note: maximize output displacement of the finger; minimize support weight under
    stiffness constraints
references:
- doi: 10.18178/ijmerr.15.2.163-173
  arxiv: null
  title: 'Compliant Mechanisms: Implementation of Topological Optimization Method
    for the Development of Robotic Gripper with Flexible Finger'
  year: 2026
  resolved: true
tags:
- grasp
- conform
- wrap
confidence: 0.65
status: verified
restricted: false
notes: 'Overlap: same monolithic-compliant family as blk_spiral_spring_monolithic_compliant
  and blk_monolithic_compliant_jointed_soft_finger; the new contribution is a documented
  SIMP+MMA design workflow with published payload figures per finger count. The fetched
  text_file contained only the journal landing page and abstract, so no geometry numbers,
  and no FDM statement beyond ''3D-printed / PLA / additive manufacturing'' - PLA
  strongly implies filament but the process is not named, so evidence sits in other_print_evidence
  per the no-inference rule. bio_scale_mm and print_scale_mm are estimates for a cobot-scale
  finger (IRB-120 class), not source values.'
provenance:
  query: TPU 95A printed compliant gripper finger
  seed: t025
  source: s2
  worker: t025
  batch: 2
---

# Topology-optimized monolithic PLA finger

Organism: None (SIMP topology-optimized compliant finger; no biological model in the source).

Structure. A single printed PLA finger whose organic material layout comes from 3D topology optimization maximizing tip output displacement, mated to weight-minimized rigid supports, assembled in 2-, 3-, and 4-finger grippers on an ABB IRB-120.

Function. Replaces articulated fingers with a jointless printed part that adapts to varied object geometries and surface textures while carrying kilogram-class loads.

Mechanism. SIMP/MMA optimization carves low-strain-energy material away, leaving compliant hinge paths inside the monolithic body; compliance makes gripping force build gradually with object shape, while the optimized supports keep the reaction structure stiff and light.

Scale: organism 80 to 150 mm; proposed brick 80 to 150 mm.

Other print evidence (not FDM):
- Monolithic PLA compliant fingers and support structures fabricated via additive manufacturing, 2/3/4-finger grippers (process family not stated in the fetched text), Lopez 2026

References:
- Compliant Mechanisms: Implementation of Topological Optimization Method for the Development of Robotic Gripper with Flexible Finger (2026), doi:10.18178/ijmerr.15.2.163-173

Notes. Overlap: same monolithic-compliant family as blk_spiral_spring_monolithic_compliant and blk_monolithic_compliant_jointed_soft_finger; the new contribution is a documented SIMP+MMA design workflow with published payload figures per finger count. The fetched text_file contained only the journal landing page and abstract, so no geometry numbers, and no FDM statement beyond '3D-printed / PLA / additive manufacturing' - PLA strongly implies filament but the process is not named, so evidence sits in other_print_evidence per the no-inference rule. bio_scale_mm and print_scale_mm are estimates for a cobot-scale finger (IRB-120 class), not source values.
