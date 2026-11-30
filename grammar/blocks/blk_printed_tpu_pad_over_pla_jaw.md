---
id: blk_printed_tpu_pad_over_pla_jaw
name: Printed TPU pad over PLA jaw
organism: None reported (a print-everything gripper fabrication study; no organism)
structure: 'A cobot fingertip in which every part except the actuators and their screws
  comes off a hobby-grade printer: a rigid PLA finger body, printed TPU flexure joints,
  a printed TPU pad on the gripping face and printed TPU tendons in place of string
  tendons and moulded urethane pads, joined by a push-fit system.'
function: 'No animal function is claimed. For the gripper it provides an adaptive
  friction grip that conforms to objects across a catalogue of shapes and sizes, and
  it makes the friction face a user-serviceable part: pad, tendon and flexure swap
  in minutes, so a worn or contaminated grip face is replaced rather than remanufactured.'
mechanism: 'The soft TPU pad deforms into the object, raising the real contact area
  and therefore the friction available for a given jaw force, while the compliant
  finger wraps the shape instead of pinching it. The printed TPU tendon returns elastic
  energy so the finger opens again without a separate spring. The catch is interface
  friction inside the mechanism: a cable running over printed PLA and printed TPU
  surfaces deforms the finger non-uniformly, and a friction model that treats asperities
  on both cable and surface, calibrated on as few as nine data points, cut soft-gripper
  tip position error from 16.1 to 2.8 percent.'
bio_scale_mm:
- 0.0
- 0.0
print_scale_mm:
- 60.0
- 100.0
fdm_evidence:
- Entire adaptive gripper printed on a hobby-grade FDM printer from PLA and TPU filaments,
  with printed tendons, printed flexure joints and printed finger pads replacing string
  tendons and moulded urethane pads, under 10 minutes push-fit assembly, stress-tested
  and evaluated on YCB objects with perturbations, Zhou & Spiers 2023 (arXiv 2305.17029)
other_print_evidence:
- Two-finger monolithic compliant gripper 3D printed in TPU on a PLA two-link arm,
  wire-actuated by a servo with two force sensors, lifting objects up to 200 g, Gutierrez
  et al. 2020 (the abstract says only '3D printed' in PLA and TPU; no process word,
  so not in fdm_evidence)
- 3D-printed PLA and TPU surfaces used as cable-contact interfaces in an elastic cable-surface
  friction model, Matte & Kwok 2024 (process not named; these are test surfaces, not
  a gripper brick)
- 'A BIO-INSPIRED FINGERTIP: 3D printed surface patterns and their role in surface
  friction, Martoredjo 2019 - the most on-topic hit in this seed, but the record carries
  no DOI, no arXiv id and an empty abstract, so it is cited nowhere and only reported
  here'
actuation:
- tendon
- servo
- passive
parameters:
- name: finger body to pad material pair
  min: null
  max: null
  unit: null
  note: PLA structure with TPU pad, tendon and flexure in one print set; neither source
    names the TPU Shore grade, which is the number a template needs
- name: grip pad footprint
  min: null
  max: null
  unit: mm
  note: not reported; sized against the widest object in the target set
- name: pad thickness
  min: null
  max: null
  unit: mm
  note: not reported; a free-standing TPU wall below about 1 mm is unreliable on FDM,
    and this is the layer that sets conformity against a concave surface
- name: printed tendon cross-section
  min: null
  max: null
  unit: mm
  note: print-in-place straps already exist in the library as blk_flat_printed_tpu_strap_tendon
    (bricks.json:5786); cross-section is what sets stretch under sustained shear
- name: push-fit joint clearance
  min: null
  max: null
  unit: mm
  note: the assembly is push-fit and takes under 10 minutes, but no tolerance reaches
    the abstract; compare blk_push_fit_elastomer_pin_insertion and blk_tpu_pin_push_fit_finger_mount
- name: gripper span versus object width
  min: null
  max: null
  unit: mm
  note: Gutierrez 2020 reports the compliant gripper performs better as the object
    width approaches the gripper width, so the pad face should be sized to the gap
    it must bridge
- name: maximum lifted mass
  min: null
  max: 200
  unit: g
  note: 200 g for the wire-actuated monolithic PLA/TPU gripper; not geometry, but
    it is the friction budget a printed pad must carry, and it is the only load figure
    in this seed
- name: tendon guide friction calibration points
  min: 9
  max: 9
  unit: data points
  note: 'Matte & Kwok 2024: their asperity model needs as few as nine measurements
    to predict tip location to 2.8 percent error; a template should ship with the
    same calibration routine because printed guides vary with infill'
references:
- doi: 10.1109/iros55552.2023.10341385
  arxiv: '2305.17029'
  title: 'InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements
    and Minimal Assembly Time'
  year: 2023
  resolved: true
- doi: 10.1115/dscc2020-3198
  arxiv: null
  title: Development of Wire Actuated Monolithic Soft Gripper Positioned by Robot
    Manipulator
  year: 2020
  resolved: true
- doi: 10.1115/1.4067066
  arxiv: null
  title: Modeling Elastic Cable-Surface Friction for Soft Robots
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- conform
- adhere
- clean
confidence: 0.8
status: merged
restricted: false
notes: 'Overlap: the printing and the tendon are already bricked - bricks.json has
  ''Assembly-free printed TPU finger joints'' (:4766), ''Monolithic TPU tendon finger''
  (:6578), ''Monolithic TPU compliant gripper jaws'' (:6560), ''Flat printed TPU strap
  tendon'' (:5786), ''Push-fit elastomer pin insertion'' (:7154), and pad_plain already
  sources blk_tpu_fingertip_cap_over_rigid_link - so the mechanism is not new. It
  is kept because it is the one FDM-filament-explicit reference in this seed for a
  printed TPU grip pad doing the holding, and for the interface-friction evidence:
  grip on the object and friction in the tendon guides are the same material pair,
  and our wiping task runs sustained shear through both, so the 9-point calibration
  routine is the concrete addition. Class fit is indirect and I have not overstated
  it: the pad grips by friction, but no coefficient of friction is reported by any
  of these three sources. bio_scale_mm is [0,0] for want of an organism; print_scale_mm
  60-100 mm is my proposal for a finger sized to YCB-scale objects, not a source figure.
  Doubt: neither gripper abstract says whether the TPU pad is bonded, over-printed
  or snapped in, which decides whether the brick is one part or a two-part interface.
  No embedded instructions found; the listed full texts for this seed were not present
  on disk.'
provenance:
  query: TPU microstructured pad friction 3D printed gripper
  seed: g009
  source: s2
  worker: g009
  batch: 3
---

# Printed TPU pad over PLA jaw

Organism: None reported (a print-everything gripper fabrication study; no organism).

Structure. A cobot fingertip in which every part except the actuators and their screws comes off a hobby-grade printer: a rigid PLA finger body, printed TPU flexure joints, a printed TPU pad on the gripping face and printed TPU tendons in place of string tendons and moulded urethane pads, joined by a push-fit system.

Function. No animal function is claimed. For the gripper it provides an adaptive friction grip that conforms to objects across a catalogue of shapes and sizes, and it makes the friction face a user-serviceable part: pad, tendon and flexure swap in minutes, so a worn or contaminated grip face is replaced rather than remanufactured.

Mechanism. The soft TPU pad deforms into the object, raising the real contact area and therefore the friction available for a given jaw force, while the compliant finger wraps the shape instead of pinching it. The printed TPU tendon returns elastic energy so the finger opens again without a separate spring. The catch is interface friction inside the mechanism: a cable running over printed PLA and printed TPU surfaces deforms the finger non-uniformly, and a friction model that treats asperities on both cable and surface, calibrated on as few as nine data points, cut soft-gripper tip position error from 16.1 to 2.8 percent.

Scale: organism 0 to 0 mm; proposed brick 60 to 100 mm.

FDM evidence:
- Entire adaptive gripper printed on a hobby-grade FDM printer from PLA and TPU filaments, with printed tendons, printed flexure joints and printed finger pads replacing string tendons and moulded urethane pads, under 10 minutes push-fit assembly, stress-tested and evaluated on YCB objects with perturbations, Zhou & Spiers 2023 (arXiv 2305.17029)

Other print evidence (not FDM):
- Two-finger monolithic compliant gripper 3D printed in TPU on a PLA two-link arm, wire-actuated by a servo with two force sensors, lifting objects up to 200 g, Gutierrez et al. 2020 (the abstract says only '3D printed' in PLA and TPU; no process word, so not in fdm_evidence)
- 3D-printed PLA and TPU surfaces used as cable-contact interfaces in an elastic cable-surface friction model, Matte & Kwok 2024 (process not named; these are test surfaces, not a gripper brick)
- A BIO-INSPIRED FINGERTIP: 3D printed surface patterns and their role in surface friction, Martoredjo 2019 - the most on-topic hit in this seed, but the record carries no DOI, no arXiv id and an empty abstract, so it is cited nowhere and only reported here

References:
- InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements and Minimal Assembly Time (2023), doi:10.1109/iros55552.2023.10341385
- Development of Wire Actuated Monolithic Soft Gripper Positioned by Robot Manipulator (2020), doi:10.1115/dscc2020-3198
- Modeling Elastic Cable-Surface Friction for Soft Robots (2024), doi:10.1115/1.4067066

Notes. Overlap: the printing and the tendon are already bricked - bricks.json has 'Assembly-free printed TPU finger joints' (:4766), 'Monolithic TPU tendon finger' (:6578), 'Monolithic TPU compliant gripper jaws' (:6560), 'Flat printed TPU strap tendon' (:5786), 'Push-fit elastomer pin insertion' (:7154), and pad_plain already sources blk_tpu_fingertip_cap_over_rigid_link - so the mechanism is not new. It is kept because it is the one FDM-filament-explicit reference in this seed for a printed TPU grip pad doing the holding, and for the interface-friction evidence: grip on the object and friction in the tendon guides are the same material pair, and our wiping task runs sustained shear through both, so the 9-point calibration routine is the concrete addition. Class fit is indirect and I have not overstated it: the pad grips by friction, but no coefficient of friction is reported by any of these three sources. bio_scale_mm is [0,0] for want of an organism; print_scale_mm 60-100 mm is my proposal for a finger sized to YCB-scale objects, not a source figure. Doubt: neither gripper abstract says whether the TPU pad is bonded, over-printed or snapped in, which decides whether the brick is one part or a two-part interface. No embedded instructions found; the listed full texts for this seed were not present on disk.
