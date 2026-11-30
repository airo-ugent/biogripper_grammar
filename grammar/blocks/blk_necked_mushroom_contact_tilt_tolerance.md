---
id: blk_necked_mushroom_contact_tilt_tolerance
name: Necked mushroom contact tilt tolerance
organism: Insect adhesive setae (Chrysomelidae leaf beetles)
structure: A mushroom contact plate carried on a stalk that narrows into a joint-like
  waist immediately under the plate, so the plate behaves as a separate element on
  a compliant neck instead of the top of a blunt column.
function: Keeps the whole plate seated when the appendage loads it at an angle, which
  is what a leg pressing on a curved or tilted surface needs. Long-term and permanent
  attachment in nature is argued to rest on this tilt tolerance.
mechanism: Tilting the contact barely changed the measured pull-off force, and the
  numerical and analytical treatment attributes that insensitivity to the optimised,
  near-uniform stress distribution under the flared plate. Adding the joint-like narrowing
  beneath the contact element further increased the tilt tolerance, because the neck
  takes the bending and leaves the plate free to rotate into the surface instead of
  peelling from one edge. The narrow waist is therefore the geometric feature that
  buys angular forgiveness.
bio_scale_mm:
- 0.05
- 0.1
print_scale_mm:
- 12.0
- 30.0
fdm_evidence: []
other_print_evidence:
- Polyvinylsiloxane mushroom-tip pillar arrays of the same family cast from templates
  (moulded, not filament printed); the necked variant is studied experimentally and
  by calculation but no printed necked version is reported, Heepe et al. 2014 (geometry
  dimensions from Heepe et al. 2010)
actuation:
- passive
- host_jaw
parameters:
- name: tilt_angle
  min: 0
  max: null
  unit: deg
  note: a range of tilt angles was tested; the span is not in the abstract I read
- name: neck_to_pillar_diameter_ratio
  min: null
  max: null
  unit: ratio
  note: the joint-like narrowing is qualitative in the abstract; a template should
    span 0.3-1.0 to test it
- name: contact_plate_diameter
  min: 0.05
  max: 0.05
  unit: mm
  note: from the shared mushroom-array geometry
- name: pillar_height
  min: 0.1
  max: 0.1
  unit: mm
  note: from the shared mushroom-array geometry
- name: pad_youngs_modulus
  min: 3
  max: 3
  unit: MPa
  note: PVS of the tested structures
- name: normal_preload
  min: 60
  max: 90
  unit: mN
  note: on a 2 mm disc, from the sibling mushroom-array papers
references:
- doi: 10.1063/1.4860991
  arxiv: null
  title: Adhesion tilt-tolerance in bio-inspired mushroom-shaped adhesive microstructure
  year: 2014
  resolved: true
- doi: 10.1098/rsif.2010.0420
  arxiv: null
  title: Suction component in adhesion of mushroom-shaped microstructure
  year: 2010
  resolved: true
tags:
- adhere
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Same structure family as the first card but a different, separable design
  feature (the waist under the plate) and a different job: angular/misalignment tolerance,
  which matters most here because the gripper works on curved and concave surfaces
  where the pad normal rotates across the stroke. It is the one feature of this family
  that FDM reproduces well at mm scale: a shallow pad on a printed compliant neck,
  no micro-features needed, hence the higher confidence - the mechanism is stress
  redistribution, which is scale-independent, not van der Waals contact. Overlaps
  pad_plain (alternative tip face) and the compliant-wrist logic of pad_pocket in
  that both decouple the mounting from the contact. print_scale_mm chosen as a single
  pad-on-neck element that tiles a fingertip face; the sources build no such device.
  Abstract-only evidence: no numeric tilt span, no neck proportions, so two parameters
  carry null values rather than invented ones.'
provenance:
  query: mushroom-shaped microstructures adhesion
  seed: s127
  source: openalex
  worker: s127
  batch: 1
---

# Necked mushroom contact tilt tolerance

Organism: Insect adhesive setae (Chrysomelidae leaf beetles).

Structure. A mushroom contact plate carried on a stalk that narrows into a joint-like waist immediately under the plate, so the plate behaves as a separate element on a compliant neck instead of the top of a blunt column.

Function. Keeps the whole plate seated when the appendage loads it at an angle, which is what a leg pressing on a curved or tilted surface needs. Long-term and permanent attachment in nature is argued to rest on this tilt tolerance.

Mechanism. Tilting the contact barely changed the measured pull-off force, and the numerical and analytical treatment attributes that insensitivity to the optimised, near-uniform stress distribution under the flared plate. Adding the joint-like narrowing beneath the contact element further increased the tilt tolerance, because the neck takes the bending and leaves the plate free to rotate into the surface instead of peelling from one edge. The narrow waist is therefore the geometric feature that buys angular forgiveness.

Scale: organism 0.05 to 0.1 mm; proposed brick 12 to 30 mm.

Other print evidence (not FDM):
- Polyvinylsiloxane mushroom-tip pillar arrays of the same family cast from templates (moulded, not filament printed); the necked variant is studied experimentally and by calculation but no printed necked version is reported, Heepe et al. 2014 (geometry dimensions from Heepe et al. 2010)

References:
- Adhesion tilt-tolerance in bio-inspired mushroom-shaped adhesive microstructure (2014), doi:10.1063/1.4860991
- Suction component in adhesion of mushroom-shaped microstructure (2010), doi:10.1098/rsif.2010.0420

Notes. Same structure family as the first card but a different, separable design feature (the waist under the plate) and a different job: angular/misalignment tolerance, which matters most here because the gripper works on curved and concave surfaces where the pad normal rotates across the stroke. It is the one feature of this family that FDM reproduces well at mm scale: a shallow pad on a printed compliant neck, no micro-features needed, hence the higher confidence - the mechanism is stress redistribution, which is scale-independent, not van der Waals contact. Overlaps pad_plain (alternative tip face) and the compliant-wrist logic of pad_pocket in that both decouple the mounting from the contact. print_scale_mm chosen as a single pad-on-neck element that tiles a fingertip face; the sources build no such device. Abstract-only evidence: no numeric tilt span, no neck proportions, so two parameters carry null values rather than invented ones.
