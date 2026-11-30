---
id: blk_camouflage_brush_hairs_capturing_soil
name: Camouflage brush hairs capturing soil particles
organism: Basicerotini and Stegomyrmecini ants (tropical camouflage ants); Cataglyphis
  (desert ant) for the curved digging and carrying hairs
structure: Adults of the tropical tribes Basicerotini and Stegomyrmecini carry specialised
  brush hairs over the body that hold minute soil particles against the cuticle, and
  desert ants have long, curved hairs on the lower surface of the head and mouthparts
  that engage loose soil. The functional unit is a nap of inclined, recurved setae
  over a patch of cuticle, not a single hair.
function: Captured soil particles stay attached and camouflage the ant with its own
  substrate; in the desert ants the same kind of long curved hair improves digging
  and carrying loose soil. Both are cases of a bristle array that deliberately picks
  up and retains granular debris.
mechanism: 'Inclined, compliant, recurved bristles form an entangled field: a particle
  that enters is caught behind a shaft or between hooked tips, and the bristles splay
  on entry and close again as the load comes off. Density, inclination and tip curvature
  set the capture threshold, and the review notes the opposite effect in other setose
  hymenopteran cuticle, which reduces accumulation and deposition of particles - so
  the same geometry either traps or sheds depending on how dense, soft and hooked
  the nap is made.'
bio_scale_mm:
- 0.5
- 3.0
print_scale_mm:
- 20.0
- 70.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: nap depth (hair length)
  min: 2.0
  max: 12.0
  unit: mm
  note: bio hairs are fractions of a millimetre; printed pile is scaled up
- name: hair pitch
  min: 1.0
  max: 5.0
  unit: mm
  note: spacing that decides capture versus shedding; dense and soft captures, sparse
    and stiff sheds
- name: tip curvature radius
  min: 0.5
  max: 3.0
  unit: mm
  note: the hook that holds a particle behind the tip
- name: inclination from normal
  min: 15
  max: 60
  unit: deg
  note: gives directional capture and a one-way raking action
- name: hair diameter
  min: 0.4
  max: 1.2
  unit: mm
  note: FDM floor; use printed pile, cut-and-clinch TPU monofilament or a printed
    loop fabric
- name: particle size captured
  min: 0.5
  max: 8.0
  unit: mm
  note: set pitch and hook depth against the debris to be held (grit, scrub media,
    swarf)
- name: backing thickness
  min: 1.0
  max: 3.0
  unit: mm
  note: compliant substrate that lets the nap conform to a curved surface
references:
- doi: 10.3762/bjnano.15.107
  arxiv: null
  title: 'Hymenoptera and biomimetic surfaces: insights and innovations'
  year: 2024
  resolved: true
tags:
- capture
- brush
- clean
- adhere
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Belongs as much to the debris capture class as to bristle and comb arrays;
  kept here because the mechanism is a bristle array and it is the only hit in the
  seed showing a brush that deliberately traps particulate. Direct fit for carrying
  and holding loose cleaning media or grit in a fingertip nap. No printed or robotic
  version in the source (it is a review; the hair functions are cited claims, not
  measurements), so both evidence lists are empty and all parameters are print-design
  estimates. Doubt worth flagging to the ranker: the same review also states that
  setose hymenopteran cuticle reduces particle accumulation, so a brush of this family
  can be self-cleaning instead of capturing unless density, softness and tip hooks
  are tuned the other way - the capture-versus-shed trade is the real content. Overlaps
  pad_bristle, and a hooked variant would also touch pad_scales for directionality.'
provenance:
  query: ant antenna cleaner strigil
  seed: s082
  source: openalex
  worker: s082
  batch: 1
---

# Camouflage brush hairs capturing soil particles

Organism: Basicerotini and Stegomyrmecini ants (tropical camouflage ants); Cataglyphis (desert ant) for the curved digging and carrying hairs.

Structure. Adults of the tropical tribes Basicerotini and Stegomyrmecini carry specialised brush hairs over the body that hold minute soil particles against the cuticle, and desert ants have long, curved hairs on the lower surface of the head and mouthparts that engage loose soil. The functional unit is a nap of inclined, recurved setae over a patch of cuticle, not a single hair.

Function. Captured soil particles stay attached and camouflage the ant with its own substrate; in the desert ants the same kind of long curved hair improves digging and carrying loose soil. Both are cases of a bristle array that deliberately picks up and retains granular debris.

Mechanism. Inclined, compliant, recurved bristles form an entangled field: a particle that enters is caught behind a shaft or between hooked tips, and the bristles splay on entry and close again as the load comes off. Density, inclination and tip curvature set the capture threshold, and the review notes the opposite effect in other setose hymenopteran cuticle, which reduces accumulation and deposition of particles - so the same geometry either traps or sheds depending on how dense, soft and hooked the nap is made.

Scale: organism 0.5 to 3 mm; proposed brick 20 to 70 mm.

References:
- Hymenoptera and biomimetic surfaces: insights and innovations (2024), doi:10.3762/bjnano.15.107

Notes. Belongs as much to the debris capture class as to bristle and comb arrays; kept here because the mechanism is a bristle array and it is the only hit in the seed showing a brush that deliberately traps particulate. Direct fit for carrying and holding loose cleaning media or grit in a fingertip nap. No printed or robotic version in the source (it is a review; the hair functions are cited claims, not measurements), so both evidence lists are empty and all parameters are print-design estimates. Doubt worth flagging to the ranker: the same review also states that setose hymenopteran cuticle reduces particle accumulation, so a brush of this family can be self-cleaning instead of capturing unless density, softness and tip hooks are tuned the other way - the capture-versus-shed trade is the real content. Overlaps pad_bristle, and a hooked variant would also touch pad_scales for directionality.
