---
id: blk_fin_ray_compliant_jaw_tip_and_its_limits
name: Fin-ray compliant jaw tip and its limits
organism: Actinopterygii (ray-finned fishes, lepidotrichia), as a passive robotic
  jaw tip
structure: A fin ray is two crossed half-shells joined along their inner faces and
  free to separate on the outer face, so the distal end flares and bends easily one
  way and resists the other. Printed as a gripper tip it becomes a wide-opening soft
  shell whose deflection is the whole compliance.
function: In the fish tail the shell pair stores and returns elastic energy each swing
  cycle while resisting the reverse bend. On a gripper the flare lets an unactuated
  jaw tip wrap irregular objects and absorb the impact of a fast approach.
mechanism: 'Closing the jaws loads the shells in their soft direction, so the tip
  gives instead of resisting, contact spreads over a large area, and no sensing or
  control is needed. The same give makes jaw-tip position a function of load: YUBI
  reports that the fin-ray-type tips adopted by earlier UMI-style handheld grippers
  give soft compliant grasping but poor positional repeatability and insufficient
  gripping force for heavy-object handling around 2 kg.'
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- UMI handheld gripper with 3D-printed soft fingers, process and material unstated,
  Chi/Xu et al. 2024 (arXiv 2402.10329)
actuation:
- passive
- host_jaw
parameters:
- name: distal flare angle of the shell pair
  min: 20
  max: 90
  unit: deg
  note: not reported by the session sources; print-template proposal for the splayed
    soft tip
- name: shell wall thickness
  min: 0.8
  max: 3.0
  unit: mm
  note: proposal; this is what decides whether the tip gives before the 2 kg force
    ceiling
- name: usable payload ceiling
  min: 0
  max: 2
  unit: kg
  note: 'sourced direction only: YUBI states fin-ray-type tips have insufficient gripping
    force for heavy-object handling around 2 kg'
- name: tip positional repeatability penalty
  min: null
  max: null
  unit: mm
  note: YUBI reports poor positional repeatability without a number; measure tip displacement
    per newton of grip force when printing a test comb
- name: tip length
  min: 15
  max: 50
  unit: mm
  note: proposal; UMI and YUBI give no finger dimensions
- name: crossed-shell curvature radius
  min: 5
  max: 25
  unit: mm
  note: proposal for the two half-shell cross-section that makes bending asymmetric
references:
- doi: null
  arxiv: '2606.10244'
  title: 'YUBI: Yielding Universal Bidigital Interface for Bimanual Dexterous Manipulation
    at Scale'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2402.10329'
  title: 'Universal Manipulation Interface: In-The-Wild Robot Teaching Without In-The-Wild
    Robots'
  year: 2024
  resolved: true
tags:
- grasp
- conform
- capture
confidence: 0.85
status: verified
restricted: false
notes: 'Overlap: repeats the mechanism of blk_fin_ray (promoted, brick fin_ray) and
  blk_fish_fin_ray_crossbeam_conforming_finger. It is kept because it contributes
  two things those cards lack: printed robotic evidence of fin-ray tips in wide use
  (UMI''s 3D-printed soft fingers) and a quantified downside (about 2 kg force ceiling,
  poor positional repeatability), which is a selection rule for the grammar rather
  than a new geometry. Organism sizes and all ''proposal'' ranges are not reported
  by these sources, which are robotics papers, and are flagged as estimates. The one-armed
  takeaway: YUBI replaced fin-ray tips with a dimensionally stable jaw to gain payload
  and repeatability, so compliant tip and stable tip are alternatives to choose between,
  not to stack.'
provenance:
  query: Universal Manipulation Interface
  seed: v008
  source: arxiv
  worker: v008
  batch: 2
---

# Fin-ray compliant jaw tip and its limits

Organism: Actinopterygii (ray-finned fishes, lepidotrichia), as a passive robotic jaw tip.

Structure. A fin ray is two crossed half-shells joined along their inner faces and free to separate on the outer face, so the distal end flares and bends easily one way and resists the other. Printed as a gripper tip it becomes a wide-opening soft shell whose deflection is the whole compliance.

Function. In the fish tail the shell pair stores and returns elastic energy each swing cycle while resisting the reverse bend. On a gripper the flare lets an unactuated jaw tip wrap irregular objects and absorb the impact of a fast approach.

Mechanism. Closing the jaws loads the shells in their soft direction, so the tip gives instead of resisting, contact spreads over a large area, and no sensing or control is needed. The same give makes jaw-tip position a function of load: YUBI reports that the fin-ray-type tips adopted by earlier UMI-style handheld grippers give soft compliant grasping but poor positional repeatability and insufficient gripping force for heavy-object handling around 2 kg.

Scale: organism 10 to 60 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- UMI handheld gripper with 3D-printed soft fingers, process and material unstated, Chi/Xu et al. 2024 (arXiv 2402.10329)

References:
- YUBI: Yielding Universal Bidigital Interface for Bimanual Dexterous Manipulation at Scale (2026), arXiv:2606.10244
- Universal Manipulation Interface: In-The-Wild Robot Teaching Without In-The-Wild Robots (2024), arXiv:2402.10329

Notes. Overlap: repeats the mechanism of blk_fin_ray (promoted, brick fin_ray) and blk_fish_fin_ray_crossbeam_conforming_finger. It is kept because it contributes two things those cards lack: printed robotic evidence of fin-ray tips in wide use (UMI's 3D-printed soft fingers) and a quantified downside (about 2 kg force ceiling, poor positional repeatability), which is a selection rule for the grammar rather than a new geometry. Organism sizes and all 'proposal' ranges are not reported by these sources, which are robotics papers, and are flagged as estimates. The one-armed takeaway: YUBI replaced fin-ray tips with a dimensionally stable jaw to gain payload and repeatability, so compliant tip and stable tip are alternatives to choose between, not to stack.
