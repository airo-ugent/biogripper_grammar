---
id: blk_pretarsal_arcus_unfolds_the_arolium
name: Pretarsal arcus unfolds the arolium
organism: Oecophylla smaragdina (weaver ant) pretarsus; Hymenoptera (bees, wasps,
  ants, sawflies) generally
structure: The arolium is a smooth blister of pad cuticle lying between the two pretarsal
  claws, and in Hymenoptera it is stiffened inside by a U-shaped endosclerite, the
  arcus. The tri-partite claw flexor muscle sits far away in the femur and tibia and
  acts through one long tendon that moves the claws and the coupled pad together.
function: 'It gives the ant a sticky sole it can switch on and off within a step:
  pulled toward the body the pad is deployed and carries more than a hundred times
  body weight on smooth glass, and at rest it stays folded and largely non-sticky
  so the leg swings free. Ants walk upside down using only a fraction of the available
  contact area, and deploy more of it when they need it.'
mechanism: A proximal pull along the tarsus tensions the claw flexor system and the
  arcus converts that axial pull into lateral spreading and eversion of the pad, so
  real contact area grows with no neural command. The ant pad cuticle is probably
  not a hydrostat, since it adjoins a large fluid-filled compartment inside the arolium,
  so the area increase comes from the internal link rather than from volume-preserving
  squash. The expansion is strongly direction-dependent, largest when the load is
  a pull along the tarsal axis, and claws and pad share the same actuator so they
  flex together.
bio_scale_mm:
- 0.05
- 0.5
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- host_jaw
parameters:
- name: pad contact length (proximo-distal)
  min: 0.049
  max: 0.075
  unit: mm
  note: 'adhesive contact of one pad: 0.049 +/- 0.007 mm (stick insect), 0.075 +/-
    0.016 mm (weaver ant)'
- name: deployment pull angle
  min: 0
  max: 45
  unit: deg
  note: measured between tarsus projection and substrate displacement; gain decays
    steadily toward 180 deg
- name: contact-area gain on deployment
  min: 1.49
  max: 2.1
  unit: ratio
  note: mean 1.49 +/- 0.63 (ants) and 1.65 +/- 1.02 (stick insects) at 0-45 deg; contact
    could more than double in the first millisecond
- name: claw angle coupled to deployment
  min: 81
  max: 86
  unit: deg
  note: 'ant claw flexion before vs 20 ms after the perturbation: pad and claws share
    one tendon'
- name: response time
  min: 0.001
  max: 0.00175
  unit: s
  note: first analysable high-speed frame after the perturbation; faster than any
    neuromuscular reflex (5-15 ms minimum)
- name: arcus link span
  min: 0.6
  max: 0.95
  unit: x printed pad face width
  note: PROPOSED - the sources describe the arcus only as a U-shaped endosclerite
    and give no dimensions
- name: printed pad face width
  min: 15
  max: 45
  unit: mm
  note: PROPOSED - replaceable cobot fingertip pad; no printed insect pad in this
    seed
- name: printed link material
  min: null
  max: null
  unit: null
  note: PROPOSED - PETG or PLA link behind a TPU skin, so the link stays rigid while
    the skin everts
references:
- doi: 10.1098/rspb.2012.2868
  arxiv: null
  title: Rapid preflexes in smooth adhesive pads of insects prevent sudden detachment
  year: 2013
  resolved: true
- doi: 10.1093/icb/42.6.1100
  arxiv: null
  title: 'An Integrative Study of Insect Adhesion: Mechanics and Wet Adhesion of Pretarsal
    Pads in Ants'
  year: 2002
  resolved: true
- doi: 10.3389/fevo.2018.00069
  arxiv: null
  title: The Evolution of Tarsal Adhesive Microstructures in Stick and Leaf Insects
    (Phasmatodea)
  year: 2018
  resolved: true
tags:
- adhere
- conform
- grasp
- wipe
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: repeats the claws-plus-arolium theme of blk_claw_rim_with_soft_pad_synergy
  (Insecta tarsi, pretarsal claws combined with arolium) and sits near blk_paired_elastically_connected_pretarsal;
  what it adds is the arcus as a rigid internal link that turns an axial tendon pull
  into lateral footprint expansion, plus the direction-dependence and the sub-2 ms
  timing, none of which those bricks carry. Print scale chosen as a fingertip element
  (20-60 mm, over which a link can realistically evert a TPU skin), since no source
  built or printed a version. FDM EVIDENCE GAP: the class asks for FDM proof and this
  seed supplies none - the sources are pure zoology and mechanics, so fdm_evidence
  is empty by rule, not by omission. Confidence rests on the printability of a link-deployed
  soft skin, not on a published print.'
provenance:
  query: insect smooth adhesive pad arolium
  seed: g019
  source: openalex
  worker: g019
  batch: 3
---

# Pretarsal arcus unfolds the arolium

Organism: Oecophylla smaragdina (weaver ant) pretarsus; Hymenoptera (bees, wasps, ants, sawflies) generally.

Structure. The arolium is a smooth blister of pad cuticle lying between the two pretarsal claws, and in Hymenoptera it is stiffened inside by a U-shaped endosclerite, the arcus. The tri-partite claw flexor muscle sits far away in the femur and tibia and acts through one long tendon that moves the claws and the coupled pad together.

Function. It gives the ant a sticky sole it can switch on and off within a step: pulled toward the body the pad is deployed and carries more than a hundred times body weight on smooth glass, and at rest it stays folded and largely non-sticky so the leg swings free. Ants walk upside down using only a fraction of the available contact area, and deploy more of it when they need it.

Mechanism. A proximal pull along the tarsus tensions the claw flexor system and the arcus converts that axial pull into lateral spreading and eversion of the pad, so real contact area grows with no neural command. The ant pad cuticle is probably not a hydrostat, since it adjoins a large fluid-filled compartment inside the arolium, so the area increase comes from the internal link rather than from volume-preserving squash. The expansion is strongly direction-dependent, largest when the load is a pull along the tarsal axis, and claws and pad share the same actuator so they flex together.

Scale: organism 0.05 to 0.5 mm; proposed brick 20 to 60 mm.

References:
- Rapid preflexes in smooth adhesive pads of insects prevent sudden detachment (2013), doi:10.1098/rspb.2012.2868
- An Integrative Study of Insect Adhesion: Mechanics and Wet Adhesion of Pretarsal Pads in Ants (2002), doi:10.1093/icb/42.6.1100
- The Evolution of Tarsal Adhesive Microstructures in Stick and Leaf Insects (Phasmatodea) (2018), doi:10.3389/fevo.2018.00069

Notes. OVERLAP: repeats the claws-plus-arolium theme of blk_claw_rim_with_soft_pad_synergy (Insecta tarsi, pretarsal claws combined with arolium) and sits near blk_paired_elastically_connected_pretarsal; what it adds is the arcus as a rigid internal link that turns an axial tendon pull into lateral footprint expansion, plus the direction-dependence and the sub-2 ms timing, none of which those bricks carry. Print scale chosen as a fingertip element (20-60 mm, over which a link can realistically evert a TPU skin), since no source built or printed a version. FDM EVIDENCE GAP: the class asks for FDM proof and this seed supplies none - the sources are pure zoology and mechanics, so fdm_evidence is empty by rule, not by omission. Confidence rests on the printability of a link-deployed soft skin, not on a published print.
