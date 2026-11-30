---
id: blk_remora_disc_lamella_slats
name: Remora disc lamella slats
organism: Remora fishes (Echeneidae, sharksuckers)
structure: A modified dorsal fin that forms a fleshy pad crossed by a series of parallel
  comb-like slats (pectinated lamellae). Each slat carries small mineralised teeth,
  the spinules, and the slats can settle down flat onto the pad surface.
function: Keeps the fish fastened to hosts that swim and turn, on smooth and rough
  marine surfaces alike, and lets it detach again without a tether. The slat series
  is what resists being slid along the host surface.
mechanism: 'The slats form a one-way step field: under the normal load they settle
  and their trailing edges plus spinules catch on the counter-surface, so shear is
  carried by interlocking and friction rather than by the pressure difference alone.
  That is why attachment survives on rough topographies such as shark skin, where
  a continuous smooth cup cannot seal; pull-off comparisons credit the teeth rather
  than the slats with most of the extra grip there. Discrete slats also let the pad
  bend over curvature and into corners, keeping several edges engaged where one continuous
  pad would lift off.'
bio_scale_mm:
- 10.0
- 120.0
print_scale_mm:
- 30.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: pad_width_mm
  min: 30.0
  max: 80.0
  unit: mm
  note: proposed fingertip-pad footprint; no size reported in the source abstract
- name: slat_count
  min: 4
  max: 14
  unit: null
  note: serial lamellae across the pad; count not reported
- name: slat_pitch_mm
  min: 3.0
  max: 8.0
  unit: mm
  note: proposed; spacing of steps along the sliding direction
- name: slat_height_mm
  min: 1.0
  max: 4.0
  unit: mm
  note: proposed; stand-up height that sets the step
- name: slat_wall_mm
  min: 0.8
  max: 2.0
  unit: mm
  note: proposed; two 0.4 mm nozzle passes so a free-standing slat survives contact
- name: trailing_edge_angle_deg
  min: 30.0
  max: 80.0
  unit: deg
  note: proposed; steeper edge resists reverse slip more but wears faster
- name: backing_thickness_mm
  min: 1.5
  max: 4.0
  unit: mm
  note: proposed compliant TPU backing that lets slats settle on a curved target
- name: slat_gap_mm
  min: 0.4
  max: 1.6
  unit: mm
  note: proposed printing clearance between adjacent slats
references:
- doi: 10.1242/jeb.123893
  arxiv: null
  title: Remora attachment is enhanced by spinule friction
  year: 2015
  resolved: true
tags:
- adhere
- conform
confidence: 0.6
status: verified
restricted: false
notes: 'Overlaps brick pad_scales (blk_snake_scale), which also gets directional friction
  from small hard elements: the remora version is a stepped slat field on a compliant
  backing that is meant to work wet and on rough surfaces. The source states the lamellae
  are homologous to dorsal-fin elements, so the slats are also a relative of brick
  fin_ray (blk_fin_ray), and the most likely mount is a skin on pad_plain. Only the
  abstract was available for this seed - no full text was pre-fetched - so it reports
  no absolute size, pitch, count or force: bio_scale_mm and every parameter are my
  proposals, not source values. print_scale_mm was chosen as a fingertip-pad footprint
  to match the pad_* tip bricks, since no printed or robotic version is named in the
  abstract. No FDM or other print evidence, so confidence rests on the mechanical
  argument: a 3 to 8 mm pitch and 1 to 4 mm step in TPU 95A over a 1.5 to 4 mm backing
  is ordinary work at a 0.4 mm nozzle; a shear coupon on a rough counter-surface is
  the test that would settle it. Two further remora-disc records surfaced in the same
  hits (10.1096/fasebj.29.1_supplement.865.9, 10.1088/1748-3190/ab3895) but returned
  no abstract text, so they are not cited here. This card shares its single reference
  with the spinule card of the same seed, so the curator should check the dedupe rule
  before promoting both.'
provenance:
  query: remora suction disc lamellae friction
  seed: s116
  source: crossref
  worker: s116
  batch: 1
---

# Remora disc lamella slats

Organism: Remora fishes (Echeneidae, sharksuckers).

Structure. A modified dorsal fin that forms a fleshy pad crossed by a series of parallel comb-like slats (pectinated lamellae). Each slat carries small mineralised teeth, the spinules, and the slats can settle down flat onto the pad surface.

Function. Keeps the fish fastened to hosts that swim and turn, on smooth and rough marine surfaces alike, and lets it detach again without a tether. The slat series is what resists being slid along the host surface.

Mechanism. The slats form a one-way step field: under the normal load they settle and their trailing edges plus spinules catch on the counter-surface, so shear is carried by interlocking and friction rather than by the pressure difference alone. That is why attachment survives on rough topographies such as shark skin, where a continuous smooth cup cannot seal; pull-off comparisons credit the teeth rather than the slats with most of the extra grip there. Discrete slats also let the pad bend over curvature and into corners, keeping several edges engaged where one continuous pad would lift off.

Scale: organism 10 to 120 mm; proposed brick 30 to 80 mm.

References:
- Remora attachment is enhanced by spinule friction (2015), doi:10.1242/jeb.123893

Notes. Overlaps brick pad_scales (blk_snake_scale), which also gets directional friction from small hard elements: the remora version is a stepped slat field on a compliant backing that is meant to work wet and on rough surfaces. The source states the lamellae are homologous to dorsal-fin elements, so the slats are also a relative of brick fin_ray (blk_fin_ray), and the most likely mount is a skin on pad_plain. Only the abstract was available for this seed - no full text was pre-fetched - so it reports no absolute size, pitch, count or force: bio_scale_mm and every parameter are my proposals, not source values. print_scale_mm was chosen as a fingertip-pad footprint to match the pad_* tip bricks, since no printed or robotic version is named in the abstract. No FDM or other print evidence, so confidence rests on the mechanical argument: a 3 to 8 mm pitch and 1 to 4 mm step in TPU 95A over a 1.5 to 4 mm backing is ordinary work at a 0.4 mm nozzle; a shear coupon on a rough counter-surface is the test that would settle it. Two further remora-disc records surfaced in the same hits (10.1096/fasebj.29.1_supplement.865.9, 10.1088/1748-3190/ab3895) but returned no abstract text, so they are not cited here. This card shares its single reference with the spinule card of the same seed, so the curator should check the dedupe rule before promoting both.
