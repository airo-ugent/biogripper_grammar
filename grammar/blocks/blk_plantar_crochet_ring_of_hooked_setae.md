---
id: blk_plantar_crochet_ring_of_hooked_setae
name: Plantar crochet ring of hooked setae
organism: Lepidoptera larvae (caterpillar abdominal proleg tip; measured in a Notodontidae
  larva)
structure: The distal end of a 0.24 mm proleg carries an incomplete circle of stiff,
  downward-pointing simple setae around the rim of the footpad, with the longest setae
  at the sides.
function: It lets the soft cup bite into bark and leaf so the animal can stand on
  curved, rough arboreal surfaces where a smooth pad alone would slide. The gap in
  the circle allows the pad to evert, unfold and be lifted clear at the end of a swing
  phase.
mechanism: 'Each seta is a strut anchored at one end and pushed sideways near its
  free tip, so its response depends on which way the surface drags past it. My inference,
  not stated by the source: inclined, slightly curved struts slip when loaded toward
  their rake direction and dig in when loaded against it, so a ring of them gives
  direction-dependent friction without any glue. Because the ring is incomplete and
  the lateral setae are longest, the pad grips hardest where the body needs transverse
  braking during a crawl.'
bio_scale_mm:
- 0.2
- 0.5
print_scale_mm:
- 12.0
- 25.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: ring diameter
  min: 12
  max: 25
  unit: mm
  note: proposed for a fingertip pad; 50-100 times the 0.24 mm biological proleg
- name: strut length
  min: 3
  max: 8
  unit: mm
  note: proposed; biological setae are 0.23-0.35 mm
- name: strut diameter
  min: 0.6
  max: 1.6
  unit: mm
  note: proposed at the FDM single-extrusion minimum for TPU so a strut does not print
    as a blob
- name: struts per ring
  min: 6
  max: 20
  unit: count
  note: proposed
- name: arc coverage of ring
  min: 0.5
  max: 0.9
  unit: fraction
  note: the source only says the circle is incomplete; the fraction is mine
- name: rake angle from pad surface
  min: 20
  max: 70
  unit: deg
  note: source says only that setae point downwards and are longest laterally; range
    is my proposal
- name: tip hook curvature radius
  min: 0.4
  max: 2.0
  unit: mm
  note: proposed; FDM cannot print a biological hook tip
references:
- doi: 10.26879/1591
  arxiv: null
  title: The winding trail of a prominent moth (Notodontidae) caterpillar from Miocene
    amber
  year: 2026
  resolved: true
- doi: 10.7736/kspe.2012.29.1.025
  arxiv: null
  title: Adaptive Gripper Mimicking Large Deforming Proleg of Hydraulic Skeleton Caterpillar
  year: 2012
  resolved: true
tags:
- grasp
- conform
- wrap
- capture
confidence: 0.5
status: verified
restricted: false
notes: 'Overlaps blk_snake_scale (anisotropic friction from a scaled pad) in principle
  but differs in geometry and use: a ring of independent, laterally graded struts
  around a compliant pad instead of overlapping ventral scales, which suits a round
  fingertip that must grip in any approach direction. Overlaps pad_bristle in using
  setae, but here the setae are load-bearing anchors, not cleaning combs. The KSPE
  2012 hit is cited because its gripper already treats the proleg elements as spines,
  giving the printed-geometry precedent; it does not describe a crochet ring. Honest
  weakness: the anisotropy is my mechanical reading of a taxonomic description of
  a single 3 mm amber inclusion, so the biological claim is thin and the brick should
  be tested against pad_scales before promotion. The 230-350 um setal tips cannot
  be printed, so the brick is a scale-up model, not a replica.'
provenance:
  query: caterpillar proleg grasping
  seed: s015
  source: s2
  worker: s015
  batch: 1
---

# Plantar crochet ring of hooked setae

Organism: Lepidoptera larvae (caterpillar abdominal proleg tip; measured in a Notodontidae larva).

Structure. The distal end of a 0.24 mm proleg carries an incomplete circle of stiff, downward-pointing simple setae around the rim of the footpad, with the longest setae at the sides.

Function. It lets the soft cup bite into bark and leaf so the animal can stand on curved, rough arboreal surfaces where a smooth pad alone would slide. The gap in the circle allows the pad to evert, unfold and be lifted clear at the end of a swing phase.

Mechanism. Each seta is a strut anchored at one end and pushed sideways near its free tip, so its response depends on which way the surface drags past it. My inference, not stated by the source: inclined, slightly curved struts slip when loaded toward their rake direction and dig in when loaded against it, so a ring of them gives direction-dependent friction without any glue. Because the ring is incomplete and the lateral setae are longest, the pad grips hardest where the body needs transverse braking during a crawl.

Scale: organism 0.2 to 0.5 mm; proposed brick 12 to 25 mm.

References:
- The winding trail of a prominent moth (Notodontidae) caterpillar from Miocene amber (2026), doi:10.26879/1591
- Adaptive Gripper Mimicking Large Deforming Proleg of Hydraulic Skeleton Caterpillar (2012), doi:10.7736/kspe.2012.29.1.025

Notes. Overlaps blk_snake_scale (anisotropic friction from a scaled pad) in principle but differs in geometry and use: a ring of independent, laterally graded struts around a compliant pad instead of overlapping ventral scales, which suits a round fingertip that must grip in any approach direction. Overlaps pad_bristle in using setae, but here the setae are load-bearing anchors, not cleaning combs. The KSPE 2012 hit is cited because its gripper already treats the proleg elements as spines, giving the printed-geometry precedent; it does not describe a crochet ring. Honest weakness: the anisotropy is my mechanical reading of a taxonomic description of a single 3 mm amber inclusion, so the biological claim is thin and the brick should be tested against pad_scales before promotion. The 230-350 um setal tips cannot be printed, so the brick is a scale-up model, not a replica.
