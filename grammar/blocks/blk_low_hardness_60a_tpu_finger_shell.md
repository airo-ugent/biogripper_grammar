---
id: blk_low_hardness_60a_tpu_finger_shell
name: Low-hardness 60A TPU finger shell
organism: None reported (FDM filament-grade study of 60A, 70A and 85A TPU; the biological
  analogue is the soft conforming skin of a fingertip or footpad)
structure: A soft gripper finger printed as one piece from a very low hardness TPU,
  60A or 70A Shore A, in the same wall geometry a moulded silicone finger would use,
  instead of the 85A to 95A filament that hobby printers print easily.
function: 'It gives a printed fingertip the compliance of cast silicone without casting:
  the finger wraps a curved object instead of bridging it, and the authors report
  more than five times the payload and more than twice the bending angle of a comparable
  traditional silicone soft gripper, at much lower fabrication time.'
mechanism: 'Bending stiffness of the wall scales with the elastomer modulus, so dropping
  the filament grade bends the same geometry much further at the same actuation, and
  the authors fitted a hyperelastic model from uniaxial tensile tests that reproduced
  the measured finger bending. Extra wrap multiplies friction hold without any vacuum,
  because more of the pad is loaded normally against the surface and the tangential
  hold is the integral of that load times mu. The catch is printability, which is
  why the harder grades dominate: this is a material knob, not a geometry knob, and
  it cuts against the finding that a harder TPU 30D out-gripped a soft TPE 88 against
  steel.'
bio_scale_mm:
- 10.0
- 40.0
print_scale_mm:
- 30.0
- 90.0
fdm_evidence:
- high-fidelity soft grippers printed in 60A and 70A Shore A TPU, plus TPU soft fingers
  of the same grades characterised in tension and matched in simulation, Meitani &
  Nisar 2025
- 85A TPU soft fingers printed as the comparison grade, Meitani & Nisar 2025
other_print_evidence:
- a traditional silicone soft gripper of similar size and shape used as the baseline,
  moulded in silicone, process otherwise unstated, Meitani & Nisar 2025
actuation:
- pneumatic
- tendon
- servo
parameters:
- name: filament Shore hardness
  min: 60
  max: 85
  unit: Shore A
  note: 60A and 70A characterised and printed, 85A printed as the common-filament
    comparison
- name: grasp capacity vs silicone baseline
  min: 5
  max: null
  unit: x
  note: reported as over five times heavier objects
- name: bending angle vs silicone baseline
  min: 2
  max: null
  unit: x
  note: reported as more than twice the bending angle
- name: hyperelastic model parameters
  min: null
  max: null
  unit: null
  note: the best-fitting model and its coefficients are the useful output and are
    in the paper's tables, not the abstract
- name: finger wall thickness
  min: null
  max: null
  unit: mm
  note: not stated; in a soft finger the wall and the modulus trade off against each
    other
- name: print orientation
  min: null
  max: null
  unit: null
  note: not stated; matters more at 60A where the filament is hard to extrude consistently
references:
- doi: 10.1109/access.2025.3642169
  arxiv: null
  title: Materials and Methods for Designing 3D-Printed Soft Robot Grippers in Low-Hardness
    (60A–70A)
  year: 2025
  resolved: true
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
tags:
- conform
- wrap
- grasp
- adhere
- wipe
confidence: 0.65
status: parked
restricted: false
notes: 'Overlap: sits with blk_structure_tuned_shore_hardness_of (status rejected;
  that one tunes apparent hardness by STRUCTURE, this one buys it from the spool,
  and the rejection may be exactly because a material knob is not a brick) and with
  the pad_plain and TPU compliant-element bricks; it also belongs to the ''TPU and
  PETG compliant elements'' class. Gutierrez is cited as a second printed-TPU monolithic
  gripper datapoint (TPU gripper, PLA arm, wire from a servo, lifting up to 200 g,
  and better when object width approaches gripper width, which is a wrap-versus-friction
  observation) and Zhou and Spiers for the printability claim that 85A TPU wants a
  direct-drive extruder. Honest limits: this is a materials card, not a mechanism
  card. The abstract reports no friction or coefficient of any kind, so its place
  in this class rests on the conformal-contact argument alone, and it belongs under
  the friction face (card 1) rather than as a pad surface of its own. Actuation is
  inferred: bending-angle soft fingers are normally pressure-driven, the abstract
  never says so, and the tendon and servo entries come from the other two references,
  not from Meitani and Nisar. bio_scale_mm 10-40 mm is my unsourced stand-in for a
  soft fingertip or footpad, and print_scale_mm 30-90 mm is proposed for a printed
  soft finger, since the source only says ''similar size and shape'' to a silicone
  part with no numbers; absolute modulus, wall thickness and print settings all need
  the full text, which is not in this batch.'
provenance:
  query: soft TPU 85A printed gripper pad friction
  seed: g016
  source: s2
  worker: g016
  batch: 3
---

# Low-hardness 60A TPU finger shell

Organism: None reported (FDM filament-grade study of 60A, 70A and 85A TPU; the biological analogue is the soft conforming skin of a fingertip or footpad).

Structure. A soft gripper finger printed as one piece from a very low hardness TPU, 60A or 70A Shore A, in the same wall geometry a moulded silicone finger would use, instead of the 85A to 95A filament that hobby printers print easily.

Function. It gives a printed fingertip the compliance of cast silicone without casting: the finger wraps a curved object instead of bridging it, and the authors report more than five times the payload and more than twice the bending angle of a comparable traditional silicone soft gripper, at much lower fabrication time.

Mechanism. Bending stiffness of the wall scales with the elastomer modulus, so dropping the filament grade bends the same geometry much further at the same actuation, and the authors fitted a hyperelastic model from uniaxial tensile tests that reproduced the measured finger bending. Extra wrap multiplies friction hold without any vacuum, because more of the pad is loaded normally against the surface and the tangential hold is the integral of that load times mu. The catch is printability, which is why the harder grades dominate: this is a material knob, not a geometry knob, and it cuts against the finding that a harder TPU 30D out-gripped a soft TPE 88 against steel.

Scale: organism 10 to 40 mm; proposed brick 30 to 90 mm.

FDM evidence:
- high-fidelity soft grippers printed in 60A and 70A Shore A TPU, plus TPU soft fingers of the same grades characterised in tension and matched in simulation, Meitani & Nisar 2025
- 85A TPU soft fingers printed as the comparison grade, Meitani & Nisar 2025

Other print evidence (not FDM):
- a traditional silicone soft gripper of similar size and shape used as the baseline, moulded in silicone, process otherwise unstated, Meitani & Nisar 2025

References:
- Materials and Methods for Designing 3D-Printed Soft Robot Grippers in Low-Hardness (60A–70A) (2025), doi:10.1109/access.2025.3642169
- InstaGrasp: An Entirely 3D Printed Adaptive Gripper with TPU Soft Elements and Minimal Assembly Time (2023), doi:10.1109/iros55552.2023.10341385
- Development of Wire Actuated Monolithic Soft Gripper Positioned by Robot Manipulator (2020), doi:10.1115/dscc2020-3198

Notes. Overlap: sits with blk_structure_tuned_shore_hardness_of (status rejected; that one tunes apparent hardness by STRUCTURE, this one buys it from the spool, and the rejection may be exactly because a material knob is not a brick) and with the pad_plain and TPU compliant-element bricks; it also belongs to the 'TPU and PETG compliant elements' class. Gutierrez is cited as a second printed-TPU monolithic gripper datapoint (TPU gripper, PLA arm, wire from a servo, lifting up to 200 g, and better when object width approaches gripper width, which is a wrap-versus-friction observation) and Zhou and Spiers for the printability claim that 85A TPU wants a direct-drive extruder. Honest limits: this is a materials card, not a mechanism card. The abstract reports no friction or coefficient of any kind, so its place in this class rests on the conformal-contact argument alone, and it belongs under the friction face (card 1) rather than as a pad surface of its own. Actuation is inferred: bending-angle soft fingers are normally pressure-driven, the abstract never says so, and the tendon and servo entries come from the other two references, not from Meitani and Nisar. bio_scale_mm 10-40 mm is my unsourced stand-in for a soft fingertip or footpad, and print_scale_mm 30-90 mm is proposed for a printed soft finger, since the source only says 'similar size and shape' to a silicone part with no numbers; absolute modulus, wall thickness and print settings all need the full text, which is not in this batch.
