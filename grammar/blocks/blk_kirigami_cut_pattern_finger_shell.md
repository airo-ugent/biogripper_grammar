---
id: blk_kirigami_cut_pattern_finger_shell
name: Kirigami cut-pattern finger shell
organism: none (kirigami sheet pattern; the brief's class covers origami and kirigami
  grippers)
structure: 'A flat or lightly pre-curved polymer sheet whose body is a lattice of
  repeating internal cuts - slots separated by narrow ligaments - so the whole sheet
  is one distributed compliant mechanism rather than a chain of joints. Buzzatto et
  al. define two classes: extension-based patterns that are pulled and curl one way,
  and a new compression-based pattern that is shortened along its axis and grips with
  a much more compact stack.'
function: The sheet closes around objects it was never shaped for and reconfigures
  after first contact, converting point contact into an enveloping one; the groups
  pick and place raw egg yolk, human hair, liquids in open vessels, and food items,
  and show the gripper being mounted and disposed of autonomously. Being cheap sheet,
  it is thrown away between contaminating jobs, which is exactly what a cleaning end-effector
  needs.
mechanism: The cuts turn a small axial displacement into large rotation at every ligament,
  so the sheet reaches bending far beyond what the solid material would tolerate at
  low stress. Both papers vary the shape of the internal cuts as the design variable
  and measure the resulting trade between tip force and grasping envelope, rather
  than tuning any actuator. Stacking layers (Liang 2023, Buzzatto 2024) lets an outer
  layer carry load while an inner one keeps the pattern free to open, and the same
  post-contact reconfiguration is what makes single-grasp object identification possible
  at all.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 40.0
- 150.0
fdm_evidence: []
other_print_evidence:
- Compression-based kirigami gripper built and experimentally compared across internal
  cut shapes (Buzzatto 2023, DOI 10.1109/iros55552.2023.10341893); fabrication process
  not stated in the abstract
- Extension-based and compression-based multi-layer kirigami grippers built and benchmarked
  on hair, egg yolk and liquids (Buzzatto 2024, DOI 10.1109/access.2024.3446729);
  process not stated in the abstract
- Multi-layer sensorised kirigami grippers with simplified sensors on the gripper
  and the actuation system (Liang 2023, DOI 10.1109/iros55552.2023.10341390); process
  not stated in the abstract
actuation:
- host_jaw
- other
parameters:
- name: sheet_thickness
  min: 0.2
  max: 1.5
  unit: mm
  note: proposed for FDM/TPU sheet or printed wall; no thickness given in the abstracts
- name: ligament_width
  min: 0.5
  max: 5
  unit: mm
  note: the hinge between cut tips; 50-350 um equivalents in the comparable laser
    film of Ham 2022, blown up to print scale
- name: slot_length
  min: 2
  max: 20
  unit: mm
  note: proposed; sets how far the pattern opens before it goes taut
- name: unit_cell_pitch
  min: 5
  max: 30
  unit: mm
  note: proposed; Ham 2022 tiles 10 x 10 mm cells, which is already print scale
- name: pattern_layers
  min: 1
  max: 3
  unit: count
  note: multi-layer stacks used by Liang 2023 and Buzzatto 2024
- name: axial_shortening
  min: 10
  max: 60
  unit: percent
  note: the compression class is driven by axial strain; range proposed
- name: cut_aspect_ratio
  min: 2
  max: 10
  unit: ratio
  note: slot length over ligament width; the cut shape is the knob the papers actually
    vary
- name: finger_blank_length
  min: 40
  max: 150
  unit: mm
  note: proposed for a cobot finger
references:
- doi: 10.1109/iros55552.2023.10341893
  arxiv: null
  title: A Soft, Multi-Layer, Kirigami Inspired Robotic Gripper with a Compact, Compression-Based
    Actuation System
  year: 2023
  resolved: true
- doi: 10.1109/access.2024.3446729
  arxiv: null
  title: Multi-Layer, Sensorized Kirigami Grippers for Delicate Yet Robust Robot Grasping
    and Single-Grasp Object Identification
  year: 2024
  resolved: true
- doi: 10.1109/iros55552.2023.10341390
  arxiv: null
  title: Employing Multi-Layer, Sensorised Kirigami Grippers for Single-Grasp Based
    Identification of Objects and Force Exertion Estimation
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- conform
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'OVERLAP: `flexure` is a single localised hinge; this is a distributed flexure
  where every ligament shares the rotation, which is why the shell can envelope an
  object. No sheet-pattern brick exists in the library, so this is the closest thing
  batch 1 has to a disposable media-holding finger (task set M1-M4 and the cloth-carrying
  jobs). DOUBT: only abstracts are available for all three papers (no OA text, no
  text_file), so every parameter is a proposal and no dimension, material or cutting
  process is reported; I record ''other'' for actuation because the abstracts describe
  a compact compression actuation system without naming the prime mover. A printed
  TPU blank with 0.8 mm ligaments is the realistic FDM route, and the risk is that
  a printed wall buckles into a wrinkle instead of rolling at the hinge. Sensing results
  (98, 94 and 97 percent classification accuracies) are not part of the brick.'
provenance:
  query: kirigami gripper grasp
  seed: s194
  source: s2
  worker: s194
  batch: 1
---

# Kirigami cut-pattern finger shell

Organism: none (kirigami sheet pattern; the brief's class covers origami and kirigami grippers).

Structure. A flat or lightly pre-curved polymer sheet whose body is a lattice of repeating internal cuts - slots separated by narrow ligaments - so the whole sheet is one distributed compliant mechanism rather than a chain of joints. Buzzatto et al. define two classes: extension-based patterns that are pulled and curl one way, and a new compression-based pattern that is shortened along its axis and grips with a much more compact stack.

Function. The sheet closes around objects it was never shaped for and reconfigures after first contact, converting point contact into an enveloping one; the groups pick and place raw egg yolk, human hair, liquids in open vessels, and food items, and show the gripper being mounted and disposed of autonomously. Being cheap sheet, it is thrown away between contaminating jobs, which is exactly what a cleaning end-effector needs.

Mechanism. The cuts turn a small axial displacement into large rotation at every ligament, so the sheet reaches bending far beyond what the solid material would tolerate at low stress. Both papers vary the shape of the internal cuts as the design variable and measure the resulting trade between tip force and grasping envelope, rather than tuning any actuator. Stacking layers (Liang 2023, Buzzatto 2024) lets an outer layer carry load while an inner one keeps the pattern free to open, and the same post-contact reconfiguration is what makes single-grasp object identification possible at all.

Scale: organism 10 to 60 mm; proposed brick 40 to 150 mm.

Other print evidence (not FDM):
- Compression-based kirigami gripper built and experimentally compared across internal cut shapes (Buzzatto 2023, DOI 10.1109/iros55552.2023.10341893); fabrication process not stated in the abstract
- Extension-based and compression-based multi-layer kirigami grippers built and benchmarked on hair, egg yolk and liquids (Buzzatto 2024, DOI 10.1109/access.2024.3446729); process not stated in the abstract
- Multi-layer sensorised kirigami grippers with simplified sensors on the gripper and the actuation system (Liang 2023, DOI 10.1109/iros55552.2023.10341390); process not stated in the abstract

References:
- A Soft, Multi-Layer, Kirigami Inspired Robotic Gripper with a Compact, Compression-Based Actuation System (2023), doi:10.1109/iros55552.2023.10341893
- Multi-Layer, Sensorized Kirigami Grippers for Delicate Yet Robust Robot Grasping and Single-Grasp Object Identification (2024), doi:10.1109/access.2024.3446729
- Employing Multi-Layer, Sensorised Kirigami Grippers for Single-Grasp Based Identification of Objects and Force Exertion Estimation (2023), doi:10.1109/iros55552.2023.10341390

Notes. OVERLAP: `flexure` is a single localised hinge; this is a distributed flexure where every ligament shares the rotation, which is why the shell can envelope an object. No sheet-pattern brick exists in the library, so this is the closest thing batch 1 has to a disposable media-holding finger (task set M1-M4 and the cloth-carrying jobs). DOUBT: only abstracts are available for all three papers (no OA text, no text_file), so every parameter is a proposal and no dimension, material or cutting process is reported; I record 'other' for actuation because the abstracts describe a compact compression actuation system without naming the prime mover. A printed TPU blank with 0.8 mm ligaments is the realistic FDM route, and the risk is that a printed wall buckles into a wrinkle instead of rolling at the hinge. Sensing results (98, 94 and 97 percent classification accuracies) are not part of the brick.
