---
id: blk_tendon_bending_segment_with_liftable
name: Tendon bending segment with liftable prolegs
organism: Caterpillar (Lepidoptera larvae), abstracted in the Shi and Scott crawling
  robot
structure: A series of flexible, 3D-printed bending segments coupled in a chain, each
  tendon-driven by its own motor, with proleg-like feet between segments; a modified
  segment adds a second bending axis for steering.
function: Bending a segment lifts its prolegs out of contact while the neighbours
  stay down, so a travelling wave of bending moves the body forward and lets it steer
  inside confined spaces. In a gripper the same segment lets a finger re-anchor partway
  along a curved surface instead of only at its tip.
mechanism: Each segment is modelled as a constant-curvature arc driven by quasi-static
  tendon displacement, so the shape of the chain is set by tendon lengths alone. Periodic
  gait inputs coordinate bending across several segments so that the feet of a shortening
  segment unload and can be lifted, while the rest keep contact and hold the body.
  Grip and release therefore come from gait timing and body elasticity, not from sensing
  or from active feet.
bio_scale_mm:
- 0.4
- 5.0
print_scale_mm:
- 40.0
- 100.0
fdm_evidence: []
other_print_evidence:
- flexible tendon-driven bending segments with prolegs, 3D printed, process and material
  not stated, Shi and Scott 2024
actuation:
- tendon
- servo
- passive
parameters:
- name: segments in chain
  min: 3
  max: 8
  unit: count
  note: source says a series, without a number; range proposed
- name: segment length
  min: 25
  max: 60
  unit: mm
  note: proposed
- name: flexible wall thickness
  min: 1
  max: 4
  unit: mm
  note: proposed; sets bending stiffness and so the load shared with the feet
- name: segment bend angle
  min: 0
  max: 90
  unit: deg
  note: proposed, consistent with a constant-curvature model
- name: tendons per segment
  min: 2
  max: 4
  unit: count
  note: proposed; 2 for one-axis bending, more with the steering axis
- name: steering extra DOF
  min: 1
  max: 1
  unit: count
  note: the modified segment adds one degree of freedom for navigation, from the source
    abstract
- name: proleg pitch
  min: 15
  max: 40
  unit: mm
  note: proposed; matches the cup pitch of the proleg grip array card
references:
- doi: 10.1109/robosoft60065.2024.10522026
  arxiv: null
  title: Crawling Gait Design for a Caterpillar-Inspired Robot with Tendon-Driven
    Flexible Bending Segments
  year: 2024
  resolved: true
tags:
- grasp
- wrap
- reach
confidence: 0.72
status: verified
restricted: false
notes: 'Overlaps route (tendon routing), flexure (compliant hinge), and blk_log_spiral
  plus taper (continuum bending chain); its new content is the coupling of a bending
  wave to a foot-lift sequence, which is what a wiping finger needs to slide-and-hold
  on a concave surface, and the fact that the segments were printed flexible and motor-driven
  individually. Highest confidence in this set because the mechanism is proven in
  a printed prototype. fdm_evidence is left empty on purpose: the abstract says 3D
  printed but never names filament, fused filament or a material, so per the rules
  it goes to other_print_evidence as an unstated process. No dimensions in the abstract,
  so both scale fields are proposals; bio_scale_mm reuses the segment-ratio derivation
  from the latch card.'
provenance:
  query: caterpillar proleg grasping
  seed: s015
  source: s2
  worker: s015
  batch: 1
---

# Tendon bending segment with liftable prolegs

Organism: Caterpillar (Lepidoptera larvae), abstracted in the Shi and Scott crawling robot.

Structure. A series of flexible, 3D-printed bending segments coupled in a chain, each tendon-driven by its own motor, with proleg-like feet between segments; a modified segment adds a second bending axis for steering.

Function. Bending a segment lifts its prolegs out of contact while the neighbours stay down, so a travelling wave of bending moves the body forward and lets it steer inside confined spaces. In a gripper the same segment lets a finger re-anchor partway along a curved surface instead of only at its tip.

Mechanism. Each segment is modelled as a constant-curvature arc driven by quasi-static tendon displacement, so the shape of the chain is set by tendon lengths alone. Periodic gait inputs coordinate bending across several segments so that the feet of a shortening segment unload and can be lifted, while the rest keep contact and hold the body. Grip and release therefore come from gait timing and body elasticity, not from sensing or from active feet.

Scale: organism 0.4 to 5 mm; proposed brick 40 to 100 mm.

Other print evidence (not FDM):
- flexible tendon-driven bending segments with prolegs, 3D printed, process and material not stated, Shi and Scott 2024

References:
- Crawling Gait Design for a Caterpillar-Inspired Robot with Tendon-Driven Flexible Bending Segments (2024), doi:10.1109/robosoft60065.2024.10522026

Notes. Overlaps route (tendon routing), flexure (compliant hinge), and blk_log_spiral plus taper (continuum bending chain); its new content is the coupling of a bending wave to a foot-lift sequence, which is what a wiping finger needs to slide-and-hold on a concave surface, and the fact that the segments were printed flexible and motor-driven individually. Highest confidence in this set because the mechanism is proven in a printed prototype. fdm_evidence is left empty on purpose: the abstract says 3D printed but never names filament, fused filament or a material, so per the rules it goes to other_print_evidence as an unstated process. No dimensions in the abstract, so both scale fields are proposals; bio_scale_mm reuses the segment-ratio derivation from the latch card.
