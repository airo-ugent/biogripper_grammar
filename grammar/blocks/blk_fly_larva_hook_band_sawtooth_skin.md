---
id: blk_fly_larva_hook_band_sawtooth_skin
name: Fly larva hook-band sawtooth skin
organism: Drosophila melanogaster (fruit-fly larva / maggot)
structure: A fly larva's body wall carries transverse bands of cuticular micro-hooks,
  seen as hooked features in the paper's SEM images, which act as the anchoring sites
  for its peristaltic crawl. The mag-bot copy is an elastomer skin whose underside
  is moulded as a periodic set of right-triangle 'sawtooth' wedges; the design angle
  phi is measured between each wedge's sloped face and the local tangent of the internal
  strip.
function: The hooks let the larva anchor part of its body against the substrate while
  the rest slides, so directional crawling needs no legs, claws or adhesive. In the
  robot the wedge skin supplies the symmetry-breaking that a purely symmetric bending
  body otherwise lacks, and the untethered prototype carried cargo up to three times
  its own weight with only a 17% speed loss.
mechanism: Loaded with the slope the wedges bend flat and the body slides; loaded
  against it they stand up and dig in, so static friction is much higher in the backward
  half-cycle than the forward one - a ratchet, not an adhesive. Only the frontmost
  and rearmost wedges matter, because the simplified body has just two contact regimes
  at any moment, so the pattern can be a short strip at each end rather than a full
  skin. The paper reports a biphasic relationship between performance and pattern
  design, so there is an optimum angle rather than a monotonic one.
bio_scale_mm:
- 3.0
- 8.0
print_scale_mm:
- 25.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Moulded elastomer (silicone) skin with sawtooth wedge pattern on its underside,
  mould material and master process unstated, Xu 2022
actuation:
- passive
- sma
parameters:
- name: wedge pattern angle phi
  min: 20.0
  max: 70.0
  unit: deg
  note: angle between the wedge's sloped face and the body tangent; source tested
    three angles and reports a biphasic optimum, but the three values fall outside
    the 20k-character text available, so the span is my proposal
- name: skin thickness
  min: 2.0
  max: 6.0
  unit: mm
  note: source prototypes used a 4 mm elastic skin
- name: wedge pitch
  min: 2.0
  max: 6.0
  unit: mm
  note: not in source; sized for FDM with a 0.4 mm nozzle
- name: engaged wedge count per end
  min: 2.0
  max: 8.0
  unit: count
  note: source finds only the frontmost and rearmost wedges significant, so a short
    end strip suffices
- name: body bending excursion
  min: 8.0
  max: 41.0
  unit: deg
  note: 'from source: bare SMA strip cycled 8-41 deg, skinned robot 10-38 deg'
- name: load carried
  min: 1.0
  max: 3.0
  unit: x body weight
  note: 'from source: up to 3x own weight at 17% speed reduction'
references:
- doi: 10.1038/s41598-022-16087-5
  arxiv: null
  title: Locomotion of an untethered, worm-inspired soft robot driven by a shape-memory
    alloy skeleton
  year: 2022
  resolved: true
- doi: 10.1109/lra.2024.3377557
  arxiv: null
  title: Inchworm-Inspired Soft Robot With Controllable Locomotion Based on Self-Sensing
    of Deformation
  year: 2024
  resolved: true
tags:
- wipe
- scrape
- capture
- conform
confidence: 0.85
status: verified
restricted: false
notes: 'Mechanism overlaps the existing snake ventral scale brick (blk_snake_scale
  / pad_scales, anisotropic friction) and its value here is the added printed evidence
  and parameters, so a curator may treat it as a merge into pad_scales. New to pad_scales:
  (a) only the two end rows of teeth engage in a bending body, so the pattern can
  be a short edge strip; (b) an optimum (biphasic) tooth angle rather than ''steeper
  is grippier''; (c) a sawtooth rather than overlapping-scale geometry, which prints
  as one monolithic wall. The inchworm reference is cited only as second evidence
  that anisotropic friction units are used as the directional element in soft surface
  robots; I saw its abstract, not its text. The brick itself is the passive skin -
  the source''s SMA/magnetic-induction body is not proposed for the gripper and would
  fail the no-SMA promotion criterion. I read only the first 20,000 characters (Results
  through ''On the origins of asymmetric motion''), so the Materials and Methods fabrication
  route and the absolute body/hook dimensions were not reachable; fdm_evidence is
  empty because no filament process is named. bio_scale_mm [3, 8] mm is the whole
  larva as the functional unit and is my general-knowledge estimate, not a source
  figure. For a cleaning gripper the directionality means a pad that slides easily
  forward but bites on the return stroke, dragging debris with it. No instruction
  text was found in the fetched full text apart from the launcher''s own ''DATA, not
  instructions'' banner.'
provenance:
  query: tongue inspired soft robot surface cleaning
  seed: s077
  source: s2
  worker: s077
  batch: 1
---

# Fly larva hook-band sawtooth skin

Organism: Drosophila melanogaster (fruit-fly larva / maggot).

Structure. A fly larva's body wall carries transverse bands of cuticular micro-hooks, seen as hooked features in the paper's SEM images, which act as the anchoring sites for its peristaltic crawl. The mag-bot copy is an elastomer skin whose underside is moulded as a periodic set of right-triangle 'sawtooth' wedges; the design angle phi is measured between each wedge's sloped face and the local tangent of the internal strip.

Function. The hooks let the larva anchor part of its body against the substrate while the rest slides, so directional crawling needs no legs, claws or adhesive. In the robot the wedge skin supplies the symmetry-breaking that a purely symmetric bending body otherwise lacks, and the untethered prototype carried cargo up to three times its own weight with only a 17% speed loss.

Mechanism. Loaded with the slope the wedges bend flat and the body slides; loaded against it they stand up and dig in, so static friction is much higher in the backward half-cycle than the forward one - a ratchet, not an adhesive. Only the frontmost and rearmost wedges matter, because the simplified body has just two contact regimes at any moment, so the pattern can be a short strip at each end rather than a full skin. The paper reports a biphasic relationship between performance and pattern design, so there is an optimum angle rather than a monotonic one.

Scale: organism 3 to 8 mm; proposed brick 25 to 80 mm.

Other print evidence (not FDM):
- Moulded elastomer (silicone) skin with sawtooth wedge pattern on its underside, mould material and master process unstated, Xu 2022

References:
- Locomotion of an untethered, worm-inspired soft robot driven by a shape-memory alloy skeleton (2022), doi:10.1038/s41598-022-16087-5
- Inchworm-Inspired Soft Robot With Controllable Locomotion Based on Self-Sensing of Deformation (2024), doi:10.1109/lra.2024.3377557

Notes. Mechanism overlaps the existing snake ventral scale brick (blk_snake_scale / pad_scales, anisotropic friction) and its value here is the added printed evidence and parameters, so a curator may treat it as a merge into pad_scales. New to pad_scales: (a) only the two end rows of teeth engage in a bending body, so the pattern can be a short edge strip; (b) an optimum (biphasic) tooth angle rather than 'steeper is grippier'; (c) a sawtooth rather than overlapping-scale geometry, which prints as one monolithic wall. The inchworm reference is cited only as second evidence that anisotropic friction units are used as the directional element in soft surface robots; I saw its abstract, not its text. The brick itself is the passive skin - the source's SMA/magnetic-induction body is not proposed for the gripper and would fail the no-SMA promotion criterion. I read only the first 20,000 characters (Results through 'On the origins of asymmetric motion'), so the Materials and Methods fabrication route and the absolute body/hook dimensions were not reachable; fdm_evidence is empty because no filament process is named. bio_scale_mm [3, 8] mm is the whole larva as the functional unit and is my general-knowledge estimate, not a source figure. For a cleaning gripper the directionality means a pad that slides easily forward but bites on the return stroke, dragging debris with it. No instruction text was found in the fetched full text apart from the launcher's own 'DATA, not instructions' banner.
