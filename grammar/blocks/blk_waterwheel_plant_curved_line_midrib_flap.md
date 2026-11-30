---
id: blk_waterwheel_plant_curved_line_midrib_flap
name: Waterwheel plant curved-line midrib flap
organism: Aldrovanda vesiculosa (waterwheel plant), the two lobes and wedge-shaped
  midrib of its aquatic leaf trap
structure: A small bivalve trap whose lobes meet along a wedge-shaped midrib; the
  transitions from midrib to lobes are curved lines of reduced stiffness rather than
  mechanical hinges.
function: Bending of the midrib closes the trap on prey, and because the lobes join
  it along soft curved lines a small midrib movement is amplified into a large lobe
  rotation.
mechanism: 'Flectofold abstracts this as curved-line folding for motion amplification:
  inflating a pneumatic cushion behind the midrib bends the midrib, and the reduced-stiffness
  curved hinge zones convert that bending into amplified flap folding. The hybrid-laminate
  tests give the transferable trend: the bending angle grows as hinge-zone stiffness
  falls and hinge width increases, and does not depend on the stiffness of the flaps.
  The amplification therefore lives entirely in the hinge zone, which is what a printed
  template should sweep.'
bio_scale_mm:
- 3.0
- 6.0
print_scale_mm:
- 30.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- hydraulic
- servo
parameters:
- name: flap_span_mm
  min: 30
  max: 70
  unit: mm
  note: proposed fingertip flip flap; the source works at 300 mm panel width
- name: hinge_line_curvature_radius_mm
  min: 15
  max: 80
  unit: mm
  note: in-plane radius of the curved hinge line; source states curved-line folding
    but gives no radius
- name: hinge_zone_width_mm
  min: 5
  max: 25
  unit: mm
  note: 'soft band between midrib and flap; source trend: angle increases with hinge
    width'
- name: stiffness_ratio_flap_to_hinge
  min: 2
  max: 10
  unit: ratio
  note: source sets this by glass-fibre ply count; the ratio itself is not given numerically
- name: flap_rotation_deg
  min: 30
  max: 90
  unit: deg
  note: related compliant folding elements reach about 90 degrees
references:
- doi: 10.3390/biomimetics6030043
  arxiv: null
  title: Deformation Behavior of Elastomer-Glass Fiber-Reinforced Plastics in Dependence
    of Pneumatic Actuation
  year: 2021
  resolved: true
- doi: 10.18419/opus-11650
  arxiv: null
  title: 'Compliant folding : design and fabrication methodology for bio-inspired
    kinetic folding mechanisms utilized by distinct flexible hinge zones'
  year: 2021
  resolved: true
tags:
- conform
- reach
- wipe
confidence: 0.5
status: verified
restricted: false
notes: 'Overlap: tip_bistable (Venus flytrap bistable leaf) - Aldrovanda is the same
  carnivorous trap family, so this card is deliberately not a snap but the curved-line
  motion-amplification rule, and I state openly that the source adds neither a printed
  build nor a measured snap force, which the batch rules require before re-carding
  a snap mechanism. No biological dimension is reported; 3-6 mm is my own estimate
  for the trap. No FDM or other print: the demonstrator is laminated FRP with a bonded
  elastomer cushion, and the only quantitative content is the qualitative trend (angle
  up with hinge width, down with stiffness, independent of flap stiffness). Confidence
  is low because an FDM analogue needs a printed TPU 95A blister bonded to a stiffer
  PETG or PLA flap, and the reported failure mode is interlaminar adhesion, exactly
  where a printed bond line is weakest. doi 10.18419/opus-11650 is cited at abstract
  level; the thesis covers Flectofold among four demonstrators.'
provenance:
  query: Flectofin Strelitzia hinge-less
  seed: c003
  source: openalex
  worker: c003
  batch: 4
---

# Waterwheel plant curved-line midrib flap

Organism: Aldrovanda vesiculosa (waterwheel plant), the two lobes and wedge-shaped midrib of its aquatic leaf trap.

Structure. A small bivalve trap whose lobes meet along a wedge-shaped midrib; the transitions from midrib to lobes are curved lines of reduced stiffness rather than mechanical hinges.

Function. Bending of the midrib closes the trap on prey, and because the lobes join it along soft curved lines a small midrib movement is amplified into a large lobe rotation.

Mechanism. Flectofold abstracts this as curved-line folding for motion amplification: inflating a pneumatic cushion behind the midrib bends the midrib, and the reduced-stiffness curved hinge zones convert that bending into amplified flap folding. The hybrid-laminate tests give the transferable trend: the bending angle grows as hinge-zone stiffness falls and hinge width increases, and does not depend on the stiffness of the flaps. The amplification therefore lives entirely in the hinge zone, which is what a printed template should sweep.

Scale: organism 3 to 6 mm; proposed brick 30 to 70 mm.

References:
- Deformation Behavior of Elastomer-Glass Fiber-Reinforced Plastics in Dependence of Pneumatic Actuation (2021), doi:10.3390/biomimetics6030043
- Compliant folding : design and fabrication methodology for bio-inspired kinetic folding mechanisms utilized by distinct flexible hinge zones (2021), doi:10.18419/opus-11650

Notes. Overlap: tip_bistable (Venus flytrap bistable leaf) - Aldrovanda is the same carnivorous trap family, so this card is deliberately not a snap but the curved-line motion-amplification rule, and I state openly that the source adds neither a printed build nor a measured snap force, which the batch rules require before re-carding a snap mechanism. No biological dimension is reported; 3-6 mm is my own estimate for the trap. No FDM or other print: the demonstrator is laminated FRP with a bonded elastomer cushion, and the only quantitative content is the qualitative trend (angle up with hinge width, down with stiffness, independent of flap stiffness). Confidence is low because an FDM analogue needs a printed TPU 95A blister bonded to a stiffer PETG or PLA flap, and the reported failure mode is interlaminar adhesion, exactly where a printed bond line is weakest. doi 10.18419/opus-11650 is cited at abstract level; the thesis covers Flectofold among four demonstrators.
