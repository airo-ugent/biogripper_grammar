---
id: blk_proleg_crochet_ring_with_swelling
name: Proleg crochet ring with swelling release
organism: Manduca sexta (tobacco hornworm) larva; abdominal proleg tip (planta), its
  crochet ring and the planta retractor muscles
structure: The bulbous tip of each abdominal proleg carries a collar of recurved stiff
  hooks and is pulled inward by the principal and accessory planta retractor muscles.
  Hemolymph pressure from behind can bulge the same tip outward, moving the hook ring
  off the substrate.
function: It anchors the larva on smooth, vertical and inverted surfaces during stance
  so the soft body can be dragged forward, and it must let go again on every step.
mechanism: 'Engagement is active: the retractor shortens and drags the crochet ring
  into the surface, and the single retractor motoneuron PPR starts firing about 0.6
  s before release, significantly earlier when the animal is upside down, which pre-tensions
  the muscle against gravity. Release is not simple relaxation - the proleg tip visibly
  swells before the retractor is activated, an indirect mechanical effect of more
  posterior segments, and that bulge unloads the hooks. The brick is a tension-loaded
  hook grip with a positive hydrostatic release stroke instead of a peel-off.'
bio_scale_mm:
- 1.5
- 3.0
print_scale_mm:
- 15.0
- 35.0
fdm_evidence: []
other_print_evidence:
- caterpillar-inspired Softworm robot bodies made by casting elastomeric polymers
  or by direct 3D printing; the abstract names no filament process so no FDM claim
  is possible, Umedachi 2016
actuation:
- tendon
- hydraulic
- passive
parameters:
- name: hook collar diameter, biological
  min: 1.5
  max: 3.0
  unit: mm
  note: derived from 30-50 planta hairs of 0.5-0.8 mm around the tip (van Griethuijsen
    2010)
- name: printed hook height
  min: 0.6
  max: 1.6
  unit: mm
  note: proposed; at least two extrusion widths so a TPU hook survives repeated engagement
- name: hook rake angle from pad face
  min: 30
  max: 70
  unit: deg
  note: proposed; crochets are recurved and key on forward shear
- name: radial swelling stroke to release
  min: 0.3
  max: 1.2
  unit: mm
  note: proposed; the bulge that unloads the hooks, inferred from observed pre-release
    swelling
- name: ridge height held while gripped
  min: 0.9
  max: 0.9
  unit: mm
  note: measured obstacle on a 7.8 mm dowel, just under one normal step lift
- name: ring spacing along a printed finger
  min: 7.5
  max: 15.0
  unit: mm
  note: biological touch-down step length is 7.5 mm, scaled up for a gripper
references:
- doi: 10.1242/jeb.173856
  arxiv: null
  title: The neuromechanics of proleg grip release
  year: 2018
  resolved: true
- doi: 10.1007/s00359-010-0525-5
  arxiv: null
  title: 'Caterpillar crawling over irregular terrain: anticipation and local sensing'
  year: 2010
  resolved: true
- doi: 10.1088/1748-3190/11/2/025001
  arxiv: null
  title: 'Softworms: the design and control of non-pneumatic, 3D-printed, deformable
    robots'
  year: 2016
  resolved: true
tags:
- grasp
- lock
- capture
- adhere
confidence: 0.6
status: verified
restricted: false
notes: Overlaps blk_plantar_crochet_ring_of_hooked_setae, which holds the passive
  hook morphology; this card adds the active side, retractor engagement with a positive
  hydrostatic release, plus the release-timing evidence. Adjacent to blk_buckling_planta_adaptive_finger
  and blk_proleg_suction_cup_grip_array. bio_scale_mm is derived from reported hair
  count and hair length, not measured; no hit here dimensions crochets. Nothing in
  this seed was printed in filament, so fdm_evidence is empty and print_scale_mm is
  a proposed fingertip pad. Hooks only hold where the counter-surface yields, i.e.
  cloth, foam or skin. No embedded instructions in the fetched text.
provenance:
  query: caterpillar proleg crochets gripping
  seed: b005
  source: openalex
  worker: b005
  batch: 3
---

# Proleg crochet ring with swelling release

Organism: Manduca sexta (tobacco hornworm) larva; abdominal proleg tip (planta), its crochet ring and the planta retractor muscles.

Structure. The bulbous tip of each abdominal proleg carries a collar of recurved stiff hooks and is pulled inward by the principal and accessory planta retractor muscles. Hemolymph pressure from behind can bulge the same tip outward, moving the hook ring off the substrate.

Function. It anchors the larva on smooth, vertical and inverted surfaces during stance so the soft body can be dragged forward, and it must let go again on every step.

Mechanism. Engagement is active: the retractor shortens and drags the crochet ring into the surface, and the single retractor motoneuron PPR starts firing about 0.6 s before release, significantly earlier when the animal is upside down, which pre-tensions the muscle against gravity. Release is not simple relaxation - the proleg tip visibly swells before the retractor is activated, an indirect mechanical effect of more posterior segments, and that bulge unloads the hooks. The brick is a tension-loaded hook grip with a positive hydrostatic release stroke instead of a peel-off.

Scale: organism 1.5 to 3 mm; proposed brick 15 to 35 mm.

Other print evidence (not FDM):
- caterpillar-inspired Softworm robot bodies made by casting elastomeric polymers or by direct 3D printing; the abstract names no filament process so no FDM claim is possible, Umedachi 2016

References:
- The neuromechanics of proleg grip release (2018), doi:10.1242/jeb.173856
- Caterpillar crawling over irregular terrain: anticipation and local sensing (2010), doi:10.1007/s00359-010-0525-5
- Softworms: the design and control of non-pneumatic, 3D-printed, deformable robots (2016), doi:10.1088/1748-3190/11/2/025001

Notes. Overlaps blk_plantar_crochet_ring_of_hooked_setae, which holds the passive hook morphology; this card adds the active side, retractor engagement with a positive hydrostatic release, plus the release-timing evidence. Adjacent to blk_buckling_planta_adaptive_finger and blk_proleg_suction_cup_grip_array. bio_scale_mm is derived from reported hair count and hair length, not measured; no hit here dimensions crochets. Nothing in this seed was printed in filament, so fdm_evidence is empty and print_scale_mm is a proposed fingertip pad. Hooks only hold where the counter-surface yields, i.e. cloth, foam or skin. No embedded instructions in the fetched text.
