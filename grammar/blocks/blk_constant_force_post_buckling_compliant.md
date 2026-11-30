---
id: blk_constant_force_post_buckling_compliant
name: Constant-force post-buckling compliant finger
organism: none (topology-optimised constant-force compliant finger, three-finger gripper)
structure: A monolithic compliant finger synthesised by topology optimisation using
  a composite objective that fixes the output force under contact and the output displacement
  before contact, with sensitivities derived for the large-deformation regime. The
  result is an organic flexure stack rather than a designed beam pair.
function: Holds a nearly constant normal force over a 15 mm stroke with no sensor,
  feedback or brake, which is the passive force ceiling a cleaning gripper needs against
  fragile or thin curved walls.
mechanism: As input displacement grows an internal post-buckling stage snaps and the
  output stops advancing, so the mechanism trades travel for a flat force plateau
  instead of rising stiffness. The plateau comes from that snap-through window, so
  the finger is bistable-like during the transition yet monostable overall and resets
  on unloading. The optimisation places the plateau at the requested input range,
  which is why both pre-contact displacement and contact force had to enter the objective.
bio_scale_mm:
- 40.0
- 80.0
print_scale_mm:
- 45.0
- 85.0
fdm_evidence: []
other_print_evidence:
- Constant-force compliant finger prototype, 3-D printed in a flexible thermoplastic
  elastomer, process not named in the abstract, Liu 2021
actuation:
- passive
- host_jaw
parameters:
- name: constant_output_force
  min: 41.9
  max: 41.9
  unit: N
  note: Measured plateau of the printed finger.
- name: input_displacement_window
  min: 15
  max: 30
  unit: mm
  note: Stroke over which the 41.9 N plateau holds.
- name: force_variation_max
  min: 2.2
  max: 2.2
  unit: '%'
  note: Worst deviation inside the constant-force range.
- name: force_variation_average
  min: 0.9
  max: 0.9
  unit: '%'
  note: Mean deviation inside the constant-force range.
- name: finger_count
  min: 3
  max: 3
  unit: count
  note: Source builds a three-fingered constant-force gripper for fragile objects.
- name: flexure_beam_thickness
  min: null
  max: null
  unit: mm
  note: Not in the abstract; must be read from the paper before templating, and it
    decides PETG versus TPU.
references:
- doi: 10.1109/tmech.2021.3077947
  arxiv: null
  title: Topology Optimization for Design of a 3D-Printed Constant-Force Compliant
    Finger
  year: 2021
  resolved: true
- doi: 10.3390/ma15072397
  arxiv: null
  title: 'Programming Soft Shape-Morphing Systems by Harnessing Strain Mismatch and
    Snap-Through Bistability: A Review'
  year: 2022
  resolved: true
tags:
- grasp
- conform
- wipe
confidence: 0.7
status: verified
restricted: false
notes: 'Measured: 41.9 N nearly constant output force over an input displacement of
  15-30 mm, maximum force variation 2.2 %, average 0.9 %, three-finger gripper variant.
  This is the only seed hit giving a printed force in newtons at gripper scale, so
  it anchors the snap-force record even though it is a constant-force stage rather
  than a full snap. Process recorded conservatively: the abstract says manufactured
  by 3-D printing using a flexible thermoplastic elastomer, which suggests filament
  extrusion but never says FDM, FFF or a filament printer, so fdm_evidence stays empty
  until the full text is checked. Wu 2022 supports reading the plateau as a post-buckling
  snap effect whose trigger threshold is set quantitatively by geometry. Overlap:
  functionally pairs with the fingertip pads and with tip_bistable (load limiting)
  but adds a measured force plateau no existing brick reports.'
provenance:
  query: 3D printed bistable curved beam snap-through force
  seed: s010
  source: openalex
  worker: s010
  batch: 4
---

# Constant-force post-buckling compliant finger

Organism: none (topology-optimised constant-force compliant finger, three-finger gripper).

Structure. A monolithic compliant finger synthesised by topology optimisation using a composite objective that fixes the output force under contact and the output displacement before contact, with sensitivities derived for the large-deformation regime. The result is an organic flexure stack rather than a designed beam pair.

Function. Holds a nearly constant normal force over a 15 mm stroke with no sensor, feedback or brake, which is the passive force ceiling a cleaning gripper needs against fragile or thin curved walls.

Mechanism. As input displacement grows an internal post-buckling stage snaps and the output stops advancing, so the mechanism trades travel for a flat force plateau instead of rising stiffness. The plateau comes from that snap-through window, so the finger is bistable-like during the transition yet monostable overall and resets on unloading. The optimisation places the plateau at the requested input range, which is why both pre-contact displacement and contact force had to enter the objective.

Scale: organism 40 to 80 mm; proposed brick 45 to 85 mm.

Other print evidence (not FDM):
- Constant-force compliant finger prototype, 3-D printed in a flexible thermoplastic elastomer, process not named in the abstract, Liu 2021

References:
- Topology Optimization for Design of a 3D-Printed Constant-Force Compliant Finger (2021), doi:10.1109/tmech.2021.3077947
- Programming Soft Shape-Morphing Systems by Harnessing Strain Mismatch and Snap-Through Bistability: A Review (2022), doi:10.3390/ma15072397

Notes. Measured: 41.9 N nearly constant output force over an input displacement of 15-30 mm, maximum force variation 2.2 %, average 0.9 %, three-finger gripper variant. This is the only seed hit giving a printed force in newtons at gripper scale, so it anchors the snap-force record even though it is a constant-force stage rather than a full snap. Process recorded conservatively: the abstract says manufactured by 3-D printing using a flexible thermoplastic elastomer, which suggests filament extrusion but never says FDM, FFF or a filament printer, so fdm_evidence stays empty until the full text is checked. Wu 2022 supports reading the plateau as a post-buckling snap effect whose trigger threshold is set quantitatively by geometry. Overlap: functionally pairs with the fingertip pads and with tip_bistable (load limiting) but adds a measured force plateau no existing brick reports.
