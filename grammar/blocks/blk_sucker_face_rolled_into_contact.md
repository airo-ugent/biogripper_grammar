---
id: blk_sucker_face_rolled_into_contact
name: Sucker face rolled into contact
organism: Octopus vulgaris / Octopus bimaculoides arms
structure: One face of the tapering arm, the oral side, is lined along its whole length
  with muscular-hydrostat suckers, and the longitudinal bundles closest to that face
  are functionally wired to it, so their contraction rolls the sucker row inward or
  exposes it outward. That face is also the arm's main chemo-tactile sensing ground.
function: The arm's job is mostly to bring the sucker-lined face onto a target surface
  and then hold and pull it, and the ability to face the suckers outward while threading
  a gap or inward while grasping is what lets one organ act as probe, wiper and gripper.
mechanism: 'Facing comes from asymmetric longitudinal contraction rather than a rotating
  joint: bundles beside the sucker row turn it inward, bundles on the far side turn
  it outward. Adhesion then supplies the normal load that conformity alone cannot,
  and since every deformation type was observed more often without sucker contact,
  adhesion supplements the wrap instead of replacing it. Liu 2026 read attachment
  from the flow rate in the suction line, so the channel that sticks is also the contact
  sensor and the arm stops reaching the moment a cup seals.'
bio_scale_mm:
- 24.0
- 200.0
print_scale_mm:
- 15.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- vacuum
- pneumatic
- tendon
- passive
parameters:
- name: suction flow rate through an unattached cup
  min: 3.5
  max: 3.5
  unit: ml/s
  note: Liu 2026 baseline that its flow sensors compare against to decide whether
    a cup has attached, so a printed version needs a defined leak path rather than
    a perfect seal.
- name: confined bore the arm negotiates
  min: 70
  max: 70
  unit: mm
  note: Mazzolai 2019 retrieve items immersed in a 70 mm diameter pipe; sets the minimum
    useful wrap radius for a sucker-faced brick.
- name: ambient pressure rating
  min: 18
  max: 18
  unit: bar
  note: The Mazzolai 2019 arm works under pressure up to 18 bar.
- name: grasping force gain from cups over the bare arm
  min: 1.4
  max: 12.5
  unit: ratio
  note: 1.4 in air, 2.4 in water, 12.5 in oil (Mazzolai 2019); the wet and oily ends
    are where a cleaning gripper actually works.
- name: holding force
  min: 3.3
  max: 3.3
  unit: N
  note: Up to 3.3 N, about 3.9 times that arm's own weight (Mazzolai 2019).
- name: cups per printed segment
  min: 1
  max: 2
  unit: count
  note: Sources say cups are evenly distributed along the arm length but give no density,
    so this is a template proposal anchored to Liu's one-segment-per-sensor layout.
- name: deformation frequency without sucker contact
  min: null
  max: null
  unit: percent
  note: Lane Kennedy 2020 report all deformation types occurring more often with no
    sucker touching anything (Chi-square 127.41, p 0.008) but give no share; design
    so the wrap still works with vacuum off.
references:
- doi: 10.1038/s41598-020-77873-7
  arxiv: null
  title: Octopus arms exhibit exceptional flexibility
  year: 2020
  resolved: true
- doi: 10.1002/aisy.201900041
  arxiv: null
  title: Octopus-Inspired Soft Arm with Suction Cups for Enhanced Grasping Tasks in
    Confined Environments
  year: 2019
  resolved: true
- doi: 10.1038/s44182-025-00066-9
  arxiv: null
  title: Underwater soft arm grasping with simplified control using octopus-inspired
    bending propagation
  year: 2026
  resolved: true
- doi: 10.3390/biomimetics10120813
  arxiv: null
  title: Design and Sensing Frameworks of Soft Octopus-Inspired Grippers Toward Artificial
    Intelligence
  year: 2025
  resolved: true
- doi: 10.48550/arxiv.2304.08413
  arxiv: null
  title: Topology, dynamics, and control of an octopus-analog muscular hydrostat
  year: 2023
  resolved: true
tags:
- adhere
- grasp
- wrap
- conform
- clean
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: the tip-pad card of this batch. It sits against pad_plain, pad_bristle
  and especially pad_pocket, which is the existing sensor-in-pad precedent; here the
  sensing is suction-line flow instead of a Hall taxel. It borrows arm geometry from
  log_spiral and taper, and its subject also feeds the adhesion-without-vacuum and
  reach-into-narrow-spaces classes, since the 70 mm pipe and the outward-facing-while-squeezing-through-a-crevice
  behaviour are the same capability from two sides. Tekinalp 2023 supplies the roll
  mechanism (suckers aligned inward or outward depending on which longitudinal bundle
  fires) and is cited from the full text, not the abstract. Print scale: a 15-45 mm
  fingertip pad carrying one or two printed cups plus a roll channel, sized to fit
  the pad family rather than scaled from the animal. Gap and doubt: no source read
  here gives sucker diameter, so this card carries no sucker-size parameter, and the
  2019 and 2026 arms are silicone composites with tendons and fluidic channels and
  state no printing process, so both evidence lists are empty even though those abstracts
  describe fabrication-relevant materials. Printed TPU cups seal worse than silicone
  on a printed substrate, so the force gains are probably optimistic for FDM; that
  caps confidence at 0.6.'
provenance:
  query: octopus arm bending wrapping kinematics
  seed: s002
  source: openalex
  worker: s002
  batch: 1
---

# Sucker face rolled into contact

Organism: Octopus vulgaris / Octopus bimaculoides arms.

Structure. One face of the tapering arm, the oral side, is lined along its whole length with muscular-hydrostat suckers, and the longitudinal bundles closest to that face are functionally wired to it, so their contraction rolls the sucker row inward or exposes it outward. That face is also the arm's main chemo-tactile sensing ground.

Function. The arm's job is mostly to bring the sucker-lined face onto a target surface and then hold and pull it, and the ability to face the suckers outward while threading a gap or inward while grasping is what lets one organ act as probe, wiper and gripper.

Mechanism. Facing comes from asymmetric longitudinal contraction rather than a rotating joint: bundles beside the sucker row turn it inward, bundles on the far side turn it outward. Adhesion then supplies the normal load that conformity alone cannot, and since every deformation type was observed more often without sucker contact, adhesion supplements the wrap instead of replacing it. Liu 2026 read attachment from the flow rate in the suction line, so the channel that sticks is also the contact sensor and the arm stops reaching the moment a cup seals.

Scale: organism 24 to 200 mm; proposed brick 15 to 45 mm.

References:
- Octopus arms exhibit exceptional flexibility (2020), doi:10.1038/s41598-020-77873-7
- Octopus-Inspired Soft Arm with Suction Cups for Enhanced Grasping Tasks in Confined Environments (2019), doi:10.1002/aisy.201900041
- Underwater soft arm grasping with simplified control using octopus-inspired bending propagation (2026), doi:10.1038/s44182-025-00066-9
- Design and Sensing Frameworks of Soft Octopus-Inspired Grippers Toward Artificial Intelligence (2025), doi:10.3390/biomimetics10120813
- Topology, dynamics, and control of an octopus-analog muscular hydrostat (2023), doi:10.48550/arxiv.2304.08413

Notes. OVERLAP: the tip-pad card of this batch. It sits against pad_plain, pad_bristle and especially pad_pocket, which is the existing sensor-in-pad precedent; here the sensing is suction-line flow instead of a Hall taxel. It borrows arm geometry from log_spiral and taper, and its subject also feeds the adhesion-without-vacuum and reach-into-narrow-spaces classes, since the 70 mm pipe and the outward-facing-while-squeezing-through-a-crevice behaviour are the same capability from two sides. Tekinalp 2023 supplies the roll mechanism (suckers aligned inward or outward depending on which longitudinal bundle fires) and is cited from the full text, not the abstract. Print scale: a 15-45 mm fingertip pad carrying one or two printed cups plus a roll channel, sized to fit the pad family rather than scaled from the animal. Gap and doubt: no source read here gives sucker diameter, so this card carries no sucker-size parameter, and the 2019 and 2026 arms are silicone composites with tendons and fluidic channels and state no printing process, so both evidence lists are empty even though those abstracts describe fabrication-relevant materials. Printed TPU cups seal worse than silicone on a printed substrate, so the force gains are probably optimistic for FDM; that caps confidence at 0.6.
