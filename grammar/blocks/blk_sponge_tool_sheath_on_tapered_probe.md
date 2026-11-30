---
id: blk_sponge_tool_sheath_on_tapered_probe
name: Sponge tool sheath on tapered probe
organism: Tursiops aduncus (Shark Bay bottlenose dolphin)
structure: Foraging dolphins break a piece of fibrous marine sponge and hold it against
  the tapered rostrum tip as a loose sheath that is worn while the beak drags through
  the substrate, and discarded or replaced between bouts. The printed equivalent is
  a tapered core with an undercut rim that a sponge or foam sleeve is pushed onto
  and pulled off.
function: 'The sheath protects the rigid rostrum from abrasion and adds a compliant,
  high-friction contact layer that sweeps sediment aside to expose prey, i.e. the
  animal carries a porous wiping tool on its manipulator tip. For our gripper this
  is task M3 (pick and hold a sponge) and the pad-carriage function for S1 to S4:
  keep a porous pad on the tip through tangential wiping drag and let it be swapped
  when fouled.'
mechanism: Retention is an interference fit on a taper plus a lip of the sleeve caught
  under a rim, so drag in the wiping direction drives the sleeve deeper onto the taper
  and tightens the fit, while pull in the reverse direction releases it. The sleeve's
  own compliance lets a flat medium bridge a concave or convex target without a mounted
  joint. No clamp, adhesive or actuator is needed, which is why this is a passive
  brick.
bio_scale_mm:
- 30.0
- 120.0
print_scale_mm:
- 35.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: core taper (included angle)
  min: 3
  max: 8
  unit: deg
  note: proposed; self-tightening below about 10 deg for TPU-on-TPU friction, not
    from any source
- name: undercut rim height
  min: 1
  max: 3
  unit: mm
  note: proposed; sets the pull-off force and the media-change force
- name: sleeve wall thickness
  min: 3
  max: 8
  unit: mm
  note: proposed; must survive wiping shear, compare the 2 mm sponge layers in Xia
    2025
- name: interference on sleeve bore
  min: 2
  max: 8
  unit: '%'
  note: proposed; press-on fit, a printed foam insert compresses far more than a moulded
    sleeve
- name: carrier length
  min: 35
  max: 80
  unit: mm
  note: proposed from a sponge-tool piece and fingertip-pad scale; no dimension reported
    in the seed hits
references:
- doi: null
  arxiv: '2308.05386'
  title: A novel tactile palm for robotic object manipulation
  year: 2023
  resolved: true
- doi: null
  arxiv: '2609.21448'
  title: 'Robotic Multiphase Interaction: Manipulating Coupled Liquid and Solid Dynamics
    with a World Model'
  year: 2026
  resolved: true
tags:
- grasp
- conform
- wipe
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'Weakest evidence of the batch, and I want that on the record: the biological
  case (dolphins wearing a sponge on the rostrum while benthic foraging) is background
  knowledge and is not in this seed''s hits, which contain no biology at all; neither
  reference supports the organism claim, they only support the printed-skin-plus-compliant-medium
  construction (2308.05386) and that a sponge is a coupled deformable-liquid object
  whose grasp stability shifts when handled (2609.21448). Criterion 4 therefore needs
  a fresh seed such as ''cetacean sponge tool use'' or OpenAlex ''sponging behaviour
  Tursiops''. Criterion 1 is met by the plain mechanical argument that a tapered socket
  with an undercut lip prints monolithically in TPU 95A at 35-80 mm. The self-tightening
  fit direction is my inference, not a measured result. High printability confidence
  (0.7) reflects only that geometry reproduces; mechanism attribution is low. Likely
  merge with the previous card as one media-carrier family, and with pad_plain as
  a media-holder variant rather than a new tip.'
provenance:
  query: sponge grasping
  seed: s181
  source: arxiv
  worker: s181
  batch: 1
---

# Sponge tool sheath on tapered probe

Organism: Tursiops aduncus (Shark Bay bottlenose dolphin).

Structure. Foraging dolphins break a piece of fibrous marine sponge and hold it against the tapered rostrum tip as a loose sheath that is worn while the beak drags through the substrate, and discarded or replaced between bouts. The printed equivalent is a tapered core with an undercut rim that a sponge or foam sleeve is pushed onto and pulled off.

Function. The sheath protects the rigid rostrum from abrasion and adds a compliant, high-friction contact layer that sweeps sediment aside to expose prey, i.e. the animal carries a porous wiping tool on its manipulator tip. For our gripper this is task M3 (pick and hold a sponge) and the pad-carriage function for S1 to S4: keep a porous pad on the tip through tangential wiping drag and let it be swapped when fouled.

Mechanism. Retention is an interference fit on a taper plus a lip of the sleeve caught under a rim, so drag in the wiping direction drives the sleeve deeper onto the taper and tightens the fit, while pull in the reverse direction releases it. The sleeve's own compliance lets a flat medium bridge a concave or convex target without a mounted joint. No clamp, adhesive or actuator is needed, which is why this is a passive brick.

Scale: organism 30 to 120 mm; proposed brick 35 to 80 mm.

References:
- A novel tactile palm for robotic object manipulation (2023), arXiv:2308.05386
- Robotic Multiphase Interaction: Manipulating Coupled Liquid and Solid Dynamics with a World Model (2026), arXiv:2609.21448

Notes. Weakest evidence of the batch, and I want that on the record: the biological case (dolphins wearing a sponge on the rostrum while benthic foraging) is background knowledge and is not in this seed's hits, which contain no biology at all; neither reference supports the organism claim, they only support the printed-skin-plus-compliant-medium construction (2308.05386) and that a sponge is a coupled deformable-liquid object whose grasp stability shifts when handled (2609.21448). Criterion 4 therefore needs a fresh seed such as 'cetacean sponge tool use' or OpenAlex 'sponging behaviour Tursiops'. Criterion 1 is met by the plain mechanical argument that a tapered socket with an undercut lip prints monolithically in TPU 95A at 35-80 mm. The self-tightening fit direction is my inference, not a measured result. High printability confidence (0.7) reflects only that geometry reproduces; mechanism attribution is low. Likely merge with the previous card as one media-carrier family, and with pad_plain as a media-holder variant rather than a new tip.
