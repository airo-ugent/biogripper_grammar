---
id: blk_print_in_place_tpu_notch_joint_tarsus
name: Print-in-place TPU notch-joint tarsus finger
organism: Insecta tarsus (no taxon named in this source; the same group's 2023 predecessor
  used hornet, Vespidae, tarsus morphology)
structure: 'A one-piece finger: five segments linked in series by compliant notch
  joints, with a string acting as the tendon along the concase side and elastomeric
  adhesive pads bonded on the outer faces. The notches are the only thin sections,
  so they and not separate hinges or springs are where the bending happens.'
function: Pulling the string curls the whole chain around the object, and the elasticity
  of the printed material unfolds it again when the pull is released, so one actuator
  grips and self-returns. The compliant construction is stated to be scalable, and
  three sizes were printed and compared on objects by weight and size, which widens
  the object range one finger family can cover.
mechanism: Bending concentrates in the notches because the segment bodies between
  them stay stiff, so the chain behaves as a printed hinge link rather than a continuum.
  Stretching the elastomeric filament around each notch stores the strain energy that
  returns the finger, replacing the metal torsion springs the earlier insect-tarsus
  versions needed. Because joint stiffness follows printed geometry instead of a purchased
  spring, a small and a large copy of the same model keep usable grasp behaviour,
  which is what a swappable wiping fingertip catalogue needs.
bio_scale_mm:
- 4.0
- 14.0
print_scale_mm:
- 45.0
- 140.0
fdm_evidence: []
other_print_evidence:
- One-piece print-in-place tendon gripper, five segments with compliant notch joints,
  stated as 3D-printed using thermoplastic polyurethane (TPU); three sizes printed
  and compared. The abstract does not name the process, so it is not claimed as FDM
  (Paderon 2025)
actuation:
- tendon
- passive
parameters:
- name: segment count
  min: 4
  max: 6
  unit: dimensionless
  note: the source uses five segments linked by notch joints
- name: notch joint width
  min: 3
  max: 10
  unit: mm
  note: proposed; sets the hinge line and where bending concentrates
- name: notch wall thickness
  min: 1.5
  max: 3.0
  unit: mm
  note: proposed; the return-stiffness knob, since the TPU itself is the spring
- name: segment length
  min: 12
  max: 35
  unit: mm
  note: proposed from a five-segment finger in the 45 to 140 mm range
- name: finger length
  min: 45
  max: 140
  unit: mm
  note: the size series is the source's point; it gives no numbers
- name: tendon routing hole diameter
  min: 1.0
  max: 2.5
  unit: mm
  note: proposed for string or monofilament through the printed chain
- name: outer-face pad recess
  min: 8
  max: 20
  unit: mm
  note: proposed seat per segment for the adhesive or sawtooth pads the source attaches
- name: printed size variants
  min: 3
  max: 3
  unit: count
  note: three sizes printed and evaluated by the source
references:
- doi: 10.1109/robio66223.2025.11376158
  arxiv: null
  title: Print-in-Place Tendon-actuated Gripper Based on Insect Tarsus for Versatile
    Object Grasping
  year: 2025
  resolved: true
- doi: 10.1109/lra.2023.3251186
  arxiv: null
  title: Insect Tarsus-Inspired Compliant Robotic Gripper With Soft Adhesive Pads
    for Versatile and Stable Object Grasping
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- conform
- wipe
- clean
confidence: 0.72
status: verified
restricted: false
notes: 'Overlap: sits with blk_tarsal_chain_with_torsion_spring_return (verified,
  Coleoptera) and the monolithic-TPU entries under the flexure brick (blk_monolithic_tpu_tendon_finger,
  blk_printed_tpu_monolithic_flexure_finger). The new content against those is a spring-free
  monolithic notch joint on an insect-tarsus chain, plus the explicit scaled-size
  series, which is the property a cloth-and-sponge fingertip catalogue wants. A multi-segment
  chain wraps a sponge and spreads normal load over a long contact arc instead of
  pinching it at three points. fdm_evidence left empty deliberately: the abstract
  says 3D-printed using TPU without naming the process, and print-in-place TPU is
  very likely fused filament, so this is the one entry a curator should re-check against
  the full paper before promoting; the single command that would close it is reading
  the Robio 2025 PDF. Every dimension is proposed by me - the abstract gives none,
  and no full text was available for this hit.'
provenance:
  query: sponge grasp gripper compliant object
  seed: m010
  source: s2
  worker: m010
  batch: 3
---

# Print-in-place TPU notch-joint tarsus finger

Organism: Insecta tarsus (no taxon named in this source; the same group's 2023 predecessor used hornet, Vespidae, tarsus morphology).

Structure. A one-piece finger: five segments linked in series by compliant notch joints, with a string acting as the tendon along the concase side and elastomeric adhesive pads bonded on the outer faces. The notches are the only thin sections, so they and not separate hinges or springs are where the bending happens.

Function. Pulling the string curls the whole chain around the object, and the elasticity of the printed material unfolds it again when the pull is released, so one actuator grips and self-returns. The compliant construction is stated to be scalable, and three sizes were printed and compared on objects by weight and size, which widens the object range one finger family can cover.

Mechanism. Bending concentrates in the notches because the segment bodies between them stay stiff, so the chain behaves as a printed hinge link rather than a continuum. Stretching the elastomeric filament around each notch stores the strain energy that returns the finger, replacing the metal torsion springs the earlier insect-tarsus versions needed. Because joint stiffness follows printed geometry instead of a purchased spring, a small and a large copy of the same model keep usable grasp behaviour, which is what a swappable wiping fingertip catalogue needs.

Scale: organism 4 to 14 mm; proposed brick 45 to 140 mm.

Other print evidence (not FDM):
- One-piece print-in-place tendon gripper, five segments with compliant notch joints, stated as 3D-printed using thermoplastic polyurethane (TPU); three sizes printed and compared. The abstract does not name the process, so it is not claimed as FDM (Paderon 2025)

References:
- Print-in-Place Tendon-actuated Gripper Based on Insect Tarsus for Versatile Object Grasping (2025), doi:10.1109/robio66223.2025.11376158
- Insect Tarsus-Inspired Compliant Robotic Gripper With Soft Adhesive Pads for Versatile and Stable Object Grasping (2023), doi:10.1109/lra.2023.3251186

Notes. Overlap: sits with blk_tarsal_chain_with_torsion_spring_return (verified, Coleoptera) and the monolithic-TPU entries under the flexure brick (blk_monolithic_tpu_tendon_finger, blk_printed_tpu_monolithic_flexure_finger). The new content against those is a spring-free monolithic notch joint on an insect-tarsus chain, plus the explicit scaled-size series, which is the property a cloth-and-sponge fingertip catalogue wants. A multi-segment chain wraps a sponge and spreads normal load over a long contact arc instead of pinching it at three points. fdm_evidence left empty deliberately: the abstract says 3D-printed using TPU without naming the process, and print-in-place TPU is very likely fused filament, so this is the one entry a curator should re-check against the full paper before promoting; the single command that would close it is reading the Robio 2025 PDF. Every dimension is proposed by me - the abstract gives none, and no full text was available for this hit.
