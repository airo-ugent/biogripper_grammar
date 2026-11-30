---
id: blk_printed_fabric_layer_jamming_palm
name: Printed fabric layer-jamming palm
organism: 'none (palm-shaped variable-stiffness gripper: two wide enclosing palm shells
  with a jammed stack of 3D-printed fabric sheets)'
structure: Two wide curved palm shells of structured 3D-printed fabric backed by soft
  pneumatic bending actuators, with loose jamming sheets layered between them and
  a sealed skin for evacuation.
function: Wraps objects of many shapes gently with almost no pushing force, then increases
  stiffness only when a load must be carried, lifting heavy objects once jammed.
mechanism: The actuators fold the conformable fabric palms around the object while
  the sheets slide freely; evacuating the stack removes air between layers so layer
  friction locks them into one load-bearing shell around the object, and venting releases
  it.
bio_scale_mm:
- 40.0
- 120.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Structured fabric sheets and palms, described in the abstract only as 3D printed
  fabrics, process and filament not stated, Zhao 2023
actuation:
- pneumatic
- vacuum
- passive
parameters:
- name: max_gripping_force_N
  min: 17
  max: 17
  unit: N
  note: measured with the palm stack jammed
- name: grip_to_pinch_ratio
  min: 42
  max: 42
  unit: '-'
  note: jammed gripping force over pinch force; pinch force is low
- name: palm_count
  min: 2
  max: 2
  unit: count
  note: two wide palms driven to enclose the object
- name: jamming_sheet_stack
  min: null
  max: null
  unit: count
  note: variable-stiffness materials compared including layer-jamming sheets; count
    and thickness not in the abstract
- name: vacuum_level
  min: null
  max: null
  unit: kPa
  note: gauge not in the abstract
references:
- doi: 10.1109/lra.2023.3266667
  arxiv: null
  title: A Palm-Shape Variable-Stiffness Gripper Based on 3D-Printed Fabric Jamming
  year: 2023
  resolved: true
tags:
- wrap
- grasp
- stiffen
- conform
confidence: 0.7
status: verified
restricted: false
notes: 'CLASS MISMATCH declared: returned by this seed for 3D printed gripper but
  it has no biological model in the abstract, so organism is none plus the device
  part per the brief''s device-paper rule. OVERLAP: adjacent to jamming_string (beaded-string
  / tension-jammed joints) - same variable-stiffness family, different physics (layer
  friction of sheets, not beads under tension) - and it competes with the palm hub
  brick as a way to build a palm. The abstract says 3D printed fabrics without naming
  FDM, FFF or a filament, so it is other_print_evidence only; my expectation is that
  the full text reports FDM-printed TPU textile, which is the one check to do before
  this becomes a brick. Measured: maximum gripping force 17 N, grip-to-pinch ratio
  42, little pushing force needed to enclose. bio_scale_mm duplicates print_scale_mm
  because there is no organism - read it as the proposed device envelope only. Value
  for the cleaning brief: a palm that is soft while conforming over a curved surface
  and rigid only while loaded is the shape a wiping or scraping brick must hold against.'
provenance:
  query: Venus flytrap inspired 3D printed gripper
  seed: c029
  source: openalex
  worker: c029
  batch: 4
---

# Printed fabric layer-jamming palm

Organism: none (palm-shaped variable-stiffness gripper: two wide enclosing palm shells with a jammed stack of 3D-printed fabric sheets).

Structure. Two wide curved palm shells of structured 3D-printed fabric backed by soft pneumatic bending actuators, with loose jamming sheets layered between them and a sealed skin for evacuation.

Function. Wraps objects of many shapes gently with almost no pushing force, then increases stiffness only when a load must be carried, lifting heavy objects once jammed.

Mechanism. The actuators fold the conformable fabric palms around the object while the sheets slide freely; evacuating the stack removes air between layers so layer friction locks them into one load-bearing shell around the object, and venting releases it.

Scale: organism 40 to 120 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- Structured fabric sheets and palms, described in the abstract only as 3D printed fabrics, process and filament not stated, Zhao 2023

References:
- A Palm-Shape Variable-Stiffness Gripper Based on 3D-Printed Fabric Jamming (2023), doi:10.1109/lra.2023.3266667

Notes. CLASS MISMATCH declared: returned by this seed for 3D printed gripper but it has no biological model in the abstract, so organism is none plus the device part per the brief's device-paper rule. OVERLAP: adjacent to jamming_string (beaded-string / tension-jammed joints) - same variable-stiffness family, different physics (layer friction of sheets, not beads under tension) - and it competes with the palm hub brick as a way to build a palm. The abstract says 3D printed fabrics without naming FDM, FFF or a filament, so it is other_print_evidence only; my expectation is that the full text reports FDM-printed TPU textile, which is the one check to do before this becomes a brick. Measured: maximum gripping force 17 N, grip-to-pinch ratio 42, little pushing force needed to enclose. bio_scale_mm duplicates print_scale_mm because there is no organism - read it as the proposed device envelope only. Value for the cleaning brief: a palm that is soft while conforming over a curved surface and rigid only while loaded is the shape a wiping or scraping brick must hold against.
