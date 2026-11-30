---
id: blk_asparagus_spine_rake_graded_along_axis
name: Asparagus spine rake graded along axis
organism: Asparagus falcatus and Asparagus setaceus (Asparagus, monocot climber),
  leaf-derived stem spines
structure: 'The spines are leaves, not epidermal outgrowths: each contains leaf tissue,
  stem tissue and, once developed, axillary-bud/lateral-shoot tissue, with a cork
  layer between leaf and stem tissue in A. setaceus and none in A. falcatus. Cell
  size falls and wall thickness rises towards the periphery as in rose prickles. Size
  and angle increase from the base of the stem towards the apex, and the largest spines
  reach about 5 mm.'
function: They keep a herbaceous scrambling stem from sliding back off its support
  while the tip keeps growing; basal spines stay small and soft and never take the
  load, apical spines do the gripping.
mechanism: A caught loop bends the spine, and the erected angle decides whether the
  loop rides over the tip or the spine takes the bending - in A. falcatus the most
  erected apical spines reach 80 deg to the axis, whereas basal ones lie flat, so
  one appendage carries the whole angle range in order. In A. setaceus every spine
  along the middle and apical segments has the same slightly stem-bent shape, giving
  a uniform rather than graded rake. Both species keep the same single-hook strength
  ceiling (Fmax/basal area below 35 N/mm2) and shed load by failing the hook rather
  than the stem.
bio_scale_mm:
- 0.5
- 5.0
print_scale_mm:
- 25.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: spine_height_mm
  min: 0.5
  max: 5.0
  unit: mm
  note: Largest spines about 5 mm; basal ones small and soft (unquantified), so the
    lower bound is my estimate for a printed starting rung.
- name: spine_angle_deg
  min: 0
  max: 80
  unit: deg
  note: 'Flat against the axis at the stem base to 80 deg erected apically in A. falcatus:
    one printed part can carry the full sweep as a gradient.'
- name: gradient_position
  min: 0.0
  max: 1.0
  unit: fraction of length
  note: Height and angle both increase monotonically from base to apex (except newly
    formed spines a few cm under the apex), so position along the brick is the single
    control variable.
- name: failure_stress_limit_N_per_mm2
  min: 0.0
  max: 35.0
  unit: N/mm2
  note: 'Shared ceiling with the rose prickles in the same paper: moderate loads break
    the hook, not the axis.'
- name: compliant_interlayer
  min: null
  max: null
  unit: null
  note: A. setaceus separates leaf from stem tissue with a cork layer, A. falcatus
    does not; in a print this is a soft TPU collar under a stiffer spine, worth two
    variants.
- name: spine_density_gradient
  min: null
  max: null
  unit: null
  note: Distribution along the stem differs between the two species (reported qualitatively,
    no counts in the text I read).
references:
- doi: 10.1371/journal.pone.0143850
  arxiv: null
  title: Rose Prickles and Asparagus Spines – Different Hook Structures as Attachment
    Devices in Climbing Plants
  year: 2015
  resolved: true
tags:
- lock
- adhere
- capture
confidence: 0.6
status: verified
restricted: false
notes: 'Card is the graded-rake idea: a brick whose hook angle and height vary along
  one axis so engagement builds up as a limb sinks into a bundle of loops or a terry
  pile, instead of one uniform hook field. Only two quantitative values come from
  the source (largest spine approx. 5 mm, most erected spine 80 deg to the axis, Fmax/basal
  area < 35 N/mm2); height, length and width differ significantly between the two
  Asparagus species (Table 2) but the numbers were beyond my text extract, and no
  counts or forces are given for Asparagus. A. setaceus spines carry lateral-shoot
  tissue and a cork layer, A. falcatus neither. OVERLAP: nearest is pad_microspine
  (fixed 30-60 deg rake, one pitch band) - this card adds a within-part angle/height
  gradient and the 35 N/mm2 ceiling; does not restate pad_bristle or the four snap
  mechanisms. FDM GAP: no printed version in the source; confidence 0.6 because a
  0.5-5 mm printed spine gradient is feasible at the top of the range but the soft
  basal rungs are below FDM resolution, and the plant''s own holding forces were never
  measured per unit area. No embedded instructions found.'
provenance:
  query: Galium aparine hooks climbing
  seed: h010
  source: openalex
  worker: h010
  batch: 4
---

# Asparagus spine rake graded along axis

Organism: Asparagus falcatus and Asparagus setaceus (Asparagus, monocot climber), leaf-derived stem spines.

Structure. The spines are leaves, not epidermal outgrowths: each contains leaf tissue, stem tissue and, once developed, axillary-bud/lateral-shoot tissue, with a cork layer between leaf and stem tissue in A. setaceus and none in A. falcatus. Cell size falls and wall thickness rises towards the periphery as in rose prickles. Size and angle increase from the base of the stem towards the apex, and the largest spines reach about 5 mm.

Function. They keep a herbaceous scrambling stem from sliding back off its support while the tip keeps growing; basal spines stay small and soft and never take the load, apical spines do the gripping.

Mechanism. A caught loop bends the spine, and the erected angle decides whether the loop rides over the tip or the spine takes the bending - in A. falcatus the most erected apical spines reach 80 deg to the axis, whereas basal ones lie flat, so one appendage carries the whole angle range in order. In A. setaceus every spine along the middle and apical segments has the same slightly stem-bent shape, giving a uniform rather than graded rake. Both species keep the same single-hook strength ceiling (Fmax/basal area below 35 N/mm2) and shed load by failing the hook rather than the stem.

Scale: organism 0.5 to 5 mm; proposed brick 25 to 90 mm.

References:
- Rose Prickles and Asparagus Spines – Different Hook Structures as Attachment Devices in Climbing Plants (2015), doi:10.1371/journal.pone.0143850

Notes. Card is the graded-rake idea: a brick whose hook angle and height vary along one axis so engagement builds up as a limb sinks into a bundle of loops or a terry pile, instead of one uniform hook field. Only two quantitative values come from the source (largest spine approx. 5 mm, most erected spine 80 deg to the axis, Fmax/basal area < 35 N/mm2); height, length and width differ significantly between the two Asparagus species (Table 2) but the numbers were beyond my text extract, and no counts or forces are given for Asparagus. A. setaceus spines carry lateral-shoot tissue and a cork layer, A. falcatus neither. OVERLAP: nearest is pad_microspine (fixed 30-60 deg rake, one pitch band) - this card adds a within-part angle/height gradient and the 35 N/mm2 ceiling; does not restate pad_bristle or the four snap mechanisms. FDM GAP: no printed version in the source; confidence 0.6 because a 0.5-5 mm printed spine gradient is feasible at the top of the range but the soft basal rungs are below FDM resolution, and the plant's own holding forces were never measured per unit area. No embedded instructions found.
