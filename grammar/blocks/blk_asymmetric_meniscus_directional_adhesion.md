---
id: blk_asymmetric_meniscus_directional_adhesion
name: Asymmetric meniscus directional adhesion
organism: Coccinella septempunctata (seven-spot ladybird) tarsal setae
structure: 'Under a single lanceolate or spatular terminal the secretion is not a
  symmetric liquid bridge: the frozen meniscus left on the substrate after detachment
  is 370-2000 nm thick on the edge toward the body and only about 100 nm (as thin
  as 50 nm) on the far edge, while the film under the flat underside stays below 10-20
  nm.'
function: It makes the foot resist being dragged toward the body during stance and
  let go at the start of the swing step, so the same pad is sticky and releasable
  without any muscle acting on the contact itself.
mechanism: Laplace pressure under a meniscus goes as the reciprocal of its size, so
  the thin far-edge film produces roughly forty times the suction of the thick body-side
  film and the far edge stays attached last. Detachment therefore nucleates at the
  thick-film side and runs across the plate as a peel, which is the same direction
  dependence the traction measurements show (stronger pulled toward the body, weaker
  pushed away). A printed contact element with a sharp thin-film leading land and
  a deep trailing liquid trough reproduces the asymmetry as geometry plus surface
  energy, with no vacuum and no adhesive.
bio_scale_mm:
- 0.001
- 0.01
print_scale_mm:
- 15.0
- 30.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: trailing (body-side) meniscus thickness
  min: 0.00037
  max: 0.002
  unit: mm
  note: cryo-SEM, male C. septempunctata on AuPd glass
- name: leading-edge fluid film thickness
  min: 5.0e-05
  max: 0.0001
  unit: mm
  note: the thin high-suction side
- name: leading:trailing suction ratio
  min: 20
  max: 40
  unit: '-'
  note: paper computes about 40x between a 50 nm and a 2 micron film
- name: contact element width
  min: 0.003
  max: 0.01
  unit: mm
  note: bio value; printed element must be scaled up
- name: printed lamella pitch
  min: 0.8
  max: 2.5
  unit: mm
  note: proposed only, at the 0.2-0.4 mm nozzle limit; no source value
- name: printed trough depth behind the leading land
  min: 0.4
  max: 1.2
  unit: mm
  note: proposed reservoir that holds the wiping fluid as the thick side of the bridge;
    no source value
- name: lean of the contact element against the drag direction
  min: 20
  max: 60
  unit: deg
  note: proposed; the bio element achieves the same effect through fluid geometry,
    not tilt
references:
- doi: 10.1038/s41598-021-87383-9
  arxiv: null
  title: Evidence for intermolecular forces involved in ladybird beetle tarsal setae
    adhesion
  year: 2021
  resolved: true
- doi: 10.1021/acsnano.4c14048
  arxiv: null
  title: Nanosized Contact Enables Faster, Stronger, and Liquid-Saving Capillary Adhesion.
  year: 2025
  resolved: true
tags:
- adhere
- wipe
- brush
- conform
confidence: 0.35
status: verified
restricted: false
notes: 'Overlap: blk_zoned_directional_tarsal_pads and blk_gecko_toe_pad_self_peeling_release
  and pad_scales (snake ventral scales) all deliver anisotropic friction, but by dry
  geometry; blk_low_friction_shearing_mushroom_array covers shear-controlled release.
  The new content is a wet, fluid-mediated asymmetry: a deliberately unequal liquid
  bridge across one contact element that fixes where peeling starts, which suits a
  gripper that drags a damp cloth in one direction and lifts in the other. Tan 2025
  is cited for the design rule that a sharper tip curvature makes the bridge form
  faster, 6-10x stronger and with at least half the liquid, which is the direction
  to push the printed leading land even though their arrays are nanoporous nanorods,
  not prints. bio_scale_mm is the setal terminal (the element that carries the bridge);
  the paper gives no whole-pad size. print_scale_mm 15-30 mm chosen as a directional
  fingertip patch, my proposal, no printed version in the sources. Risk: at mm scale
  the Laplace term collapses to a shape effect and the whole advantage may reduce
  to inclined lamellae; also needs a supplied fluid film. No FDM evidence in this
  seed.'
provenance:
  query: beetle tarsal setae wet adhesion
  seed: g012
  source: s2
  worker: g012
  batch: 3
---

# Asymmetric meniscus directional adhesion

Organism: Coccinella septempunctata (seven-spot ladybird) tarsal setae.

Structure. Under a single lanceolate or spatular terminal the secretion is not a symmetric liquid bridge: the frozen meniscus left on the substrate after detachment is 370-2000 nm thick on the edge toward the body and only about 100 nm (as thin as 50 nm) on the far edge, while the film under the flat underside stays below 10-20 nm.

Function. It makes the foot resist being dragged toward the body during stance and let go at the start of the swing step, so the same pad is sticky and releasable without any muscle acting on the contact itself.

Mechanism. Laplace pressure under a meniscus goes as the reciprocal of its size, so the thin far-edge film produces roughly forty times the suction of the thick body-side film and the far edge stays attached last. Detachment therefore nucleates at the thick-film side and runs across the plate as a peel, which is the same direction dependence the traction measurements show (stronger pulled toward the body, weaker pushed away). A printed contact element with a sharp thin-film leading land and a deep trailing liquid trough reproduces the asymmetry as geometry plus surface energy, with no vacuum and no adhesive.

Scale: organism 0.001 to 0.01 mm; proposed brick 15 to 30 mm.

References:
- Evidence for intermolecular forces involved in ladybird beetle tarsal setae adhesion (2021), doi:10.1038/s41598-021-87383-9
- Nanosized Contact Enables Faster, Stronger, and Liquid-Saving Capillary Adhesion. (2025), doi:10.1021/acsnano.4c14048

Notes. Overlap: blk_zoned_directional_tarsal_pads and blk_gecko_toe_pad_self_peeling_release and pad_scales (snake ventral scales) all deliver anisotropic friction, but by dry geometry; blk_low_friction_shearing_mushroom_array covers shear-controlled release. The new content is a wet, fluid-mediated asymmetry: a deliberately unequal liquid bridge across one contact element that fixes where peeling starts, which suits a gripper that drags a damp cloth in one direction and lifts in the other. Tan 2025 is cited for the design rule that a sharper tip curvature makes the bridge form faster, 6-10x stronger and with at least half the liquid, which is the direction to push the printed leading land even though their arrays are nanoporous nanorods, not prints. bio_scale_mm is the setal terminal (the element that carries the bridge); the paper gives no whole-pad size. print_scale_mm 15-30 mm chosen as a directional fingertip patch, my proposal, no printed version in the sources. Risk: at mm scale the Laplace term collapses to a shape effect and the whole advantage may reduce to inclined lamellae; also needs a supplied fluid film. No FDM evidence in this seed.
