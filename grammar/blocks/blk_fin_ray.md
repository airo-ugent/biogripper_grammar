---
id: blk_fin_ray
name: Fish fin ray (lepidotrichia)
organism: Actinopterygii (ray-finned fishes)
structure: Each fin ray is two segmented bony half-rays (hemitrichs) joined along
  their length by collagen and soft tissue.
function: 'Fin shape control: the ray bends toward a push instead of away from it,
  and muscles can curve it actively.'
mechanism: Shifting one hemitrich along the other bends the ray because the two are
  tied together; a triangular printed analogue with cross ribs wraps toward a contact
  (Fin Ray effect).
bio_scale_mm:
- 5.0
- 100.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence:
- 'Crooks et al. 2016: NinjaFlex/PLA Fin Ray gripper for Baxter (FDM), besides a PolyJet
  version'
other_print_evidence:
- 'Crooks et al. 2016: Connex Objet500 multi-material (PolyJet) hand'
- 'Hannard et al. 2021: printed segmented rays with soft interfaces; process not FDM'
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: pitch_mm
  min: 5.0
  max: 20.0
  unit: mm
  note: segment length along the ray
- name: length_mm
  min: 40.0
  max: 120.0
  unit: mm
  note: null
- name: base_mm
  min: 15.0
  max: 40.0
  unit: mm
  note: null
- name: rib_count
  min: 4
  max: 12
  unit: null
  note: null
- name: rib_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: null
- name: wall_mm
  min: 0.8
  max: 2.5
  unit: mm
  note: null
references:
- doi: 10.1098/rsif.2006.0181
  arxiv: null
  title: The mechanics of active fin-shape control in ray-finned fishes
  year: 2007
  resolved: true
- doi: 10.3389/frobt.2016.00070
  arxiv: null
  title: 'Fin Ray Effect Inspired Soft Robotic Gripper: From the RoboSoft Grand Challenge
    toward Optimization'
  year: 2016
  resolved: true
- doi: 10.1126/scirobotics.abf9710
  arxiv: null
  title: Segmentations in fins enable large morphing amplitudes combined with high
    flexural stiffness for fish-inspired robotic materials
  year: 2021
  resolved: true
tags:
- grasp
- conform
- wrap
- wipe
confidence: 0.85
status: promoted
restricted: false
notes: Cited by brick fin_ray. Passive Fin Ray fits any jaw; the bilaminar variant
  makes it tendon-controllable.
provenance:
  query: fin ray effect gripper; active fin-shape control hemitrich
  seed: s000
  source: curator
  worker: curator
  batch: 0
---

# Fish fin ray (lepidotrichia)

Organism: Actinopterygii (ray-finned fishes).

Structure. Each fin ray is two segmented bony half-rays (hemitrichs) joined along their length by collagen and soft tissue.

Function. Fin shape control: the ray bends toward a push instead of away from it, and muscles can curve it actively.

Mechanism. Shifting one hemitrich along the other bends the ray because the two are tied together; a triangular printed analogue with cross ribs wraps toward a contact (Fin Ray effect).

Scale: organism 5 to 100 mm; proposed brick 40 to 120 mm.

FDM evidence:
- Crooks et al. 2016: NinjaFlex/PLA Fin Ray gripper for Baxter (FDM), besides a PolyJet version

Other print evidence (not FDM):
- Crooks et al. 2016: Connex Objet500 multi-material (PolyJet) hand
- Hannard et al. 2021: printed segmented rays with soft interfaces; process not FDM

References:
- The mechanics of active fin-shape control in ray-finned fishes (2007), doi:10.1098/rsif.2006.0181
- Fin Ray Effect Inspired Soft Robotic Gripper: From the RoboSoft Grand Challenge toward Optimization (2016), doi:10.3389/frobt.2016.00070
- Segmentations in fins enable large morphing amplitudes combined with high flexural stiffness for fish-inspired robotic materials (2021), doi:10.1126/scirobotics.abf9710

Notes. Cited by brick fin_ray. Passive Fin Ray fits any jaw; the bilaminar variant makes it tendon-controllable.
