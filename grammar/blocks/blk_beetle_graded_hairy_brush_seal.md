---
id: blk_beetle_graded_hairy_brush_seal
name: Beetle graded hairy brush seal
organism: Pachnoda marginata (Congo rose chafer), 'hairy brush' of curved setae on
  the ventral side of the tibial base at the foreleg femoro-tibial joint
structure: Some tens of long curved setae, 100-600 µm in length and 10-15 µm thick
  at the base, cover the ventral tibial base behind the trough. Their length grades
  smoothly across the field, shortest distally and longest proximally, and each shaft
  is sculptured with numerous small, sharp, semi-adjacent notches whose tips point
  toward the seta apex.
function: 'The brush fills and wipes the ventral gap of a digging joint: at about
  90 deg tibia-femur angle it completely occupies that gap, and with the brush left
  on, far fewer particles stayed on the ventral femoral wall than in the matched experiment
  where it was cut off, so it both blocks ingress and drags debris out as the joint
  cycles.'
mechanism: 'The gap it must close changes with joint angle, and a graded bristle field
  answers that with a changing number of working setae: the longest proximal setae
  merely lie on the femur at full extension, and as flexion continues successively
  more setae touch down and slide along the femoral wall while their spacing tightens,
  so the swept band and the contact density grow exactly where more of the condyle
  is exposed. Each stroke is a translated drag of compliant cantilevers over a convex
  surface, so the brush conforms to the curvature without any linkage. The apically
  pointed notches bias drag along the shaft, so debris is pushed outward off the tip
  side rather than being raked back into the joint.'
bio_scale_mm:
- 0.1
- 0.6
print_scale_mm:
- 20.0
- 45.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: seta_short_mm
  min: 5
  max: 12
  unit: mm
  note: distal end of the gradient (bio 100-200 µm at ~50-60x)
- name: seta_long_mm
  min: 20
  max: 32
  unit: mm
  note: proximal end of the gradient (bio up to 600 µm)
- name: seta_d_mm
  min: 0.8
  max: 1.5
  unit: mm
  note: bio 10-15 µm at base; print floor 0.8 mm
- name: seta_count
  min: 20
  max: 60
  unit: count
  note: bio 'some tens'
- name: full_cover_angle_deg
  min: 60
  max: 110
  unit: deg
  note: angle at which the field spans the gap; bio observation at about 90 deg
- name: curv_radius_mm
  min: 5
  max: 15
  unit: mm
  note: setae are curved in the source; curvature sets the resting lay-down direction
- name: sweep_len_mm
  min: 3
  max: 12
  unit: mm
  note: sliding travel of the tips on the counterpart per stroke; proposed, not measured
- name: notch_pitch_mm
  min: 0.2
  max: 0.6
  unit: mm
  note: surface notches point apically; sub-resolution at 50x, so emulate with a sawn
    or raster-tilted leading face (cf. raster-steered printed TPU bristles in pad_bristle)
references:
- doi: 10.1038/s42003-022-03924-6
  arxiv: null
  title: 'Smart joints: auto-cleaning mechanism in the legs of beetles'
  year: 2022
  resolved: true
tags:
- brush
- clean
- wipe
- conform
- reach
confidence: 0.55
status: merged
restricted: false
notes: 'OVERLAP: pad_bristle, heavily - the library already holds ''length-tuned flat
  bristle field'', ''backward-raked bristle friction diode'', ''raster-steered printed
  TPU bristle'' and ''gap-sized conical bristle interference brush''. The one genuinely
  new parameter this reference contributes is the graded length across one field that
  makes engagement count a function of joint angle (variable contact width with articulation),
  which none of those sources reports; if the librarian wants no new brick, file it
  as a source line under pad_bristle. MEASURED VALUES FROM THE SOURCE: setae 100-600
  µm long, 10-15 µm thick at base, curved, tens in number, length graded distal-short
  to proximal-long; shaft notches small, numerous, semi-adjacent, directed toward
  the apex; ventral gap completely filled at ~90 deg; 100 tibia strokes in the brush
  test; removed-brush control left visibly more particles on the femoral wall; test
  particles 1-3, 2-5, 20-50 µm and soil 0.0002-2.0 mm. WHAT IT DOES AND DOES NOT DO
  MECHANICALLY: it is a passive, angle-dependent brush wiper and ingress barrier carried
  on the moving link; it applies no measurable normal force, is not a scraper (its
  tips bend rather than dig), and the paper gives no force, no stiffness, no friction
  coefficient and no count of particles removed - the removal claim is visual, so
  the analogy to a loaded wiping brush is WEAK and must be reported as such. The directional-notches
  friction claim is the authors'' inference from orientation, not a measurement. FDM:
  nothing printed in this source. PRINT SCALE CHOICE: ~50-60x on seta length gives
  a 5-32 mm graded field on a 20-45 mm segment, i.e. the same envelope as an existing
  pad_bristle template, printable in TPU 95A. No instruction-like text in the fetched
  file apart from the pipeline banner.'
provenance:
  query: insect grooming compound eye cleaning leg
  seed: a02
  source: s2
  worker: a02
  batch: 5
---

# Beetle graded hairy brush seal

Organism: Pachnoda marginata (Congo rose chafer), 'hairy brush' of curved setae on the ventral side of the tibial base at the foreleg femoro-tibial joint.

Structure. Some tens of long curved setae, 100-600 µm in length and 10-15 µm thick at the base, cover the ventral tibial base behind the trough. Their length grades smoothly across the field, shortest distally and longest proximally, and each shaft is sculptured with numerous small, sharp, semi-adjacent notches whose tips point toward the seta apex.

Function. The brush fills and wipes the ventral gap of a digging joint: at about 90 deg tibia-femur angle it completely occupies that gap, and with the brush left on, far fewer particles stayed on the ventral femoral wall than in the matched experiment where it was cut off, so it both blocks ingress and drags debris out as the joint cycles.

Mechanism. The gap it must close changes with joint angle, and a graded bristle field answers that with a changing number of working setae: the longest proximal setae merely lie on the femur at full extension, and as flexion continues successively more setae touch down and slide along the femoral wall while their spacing tightens, so the swept band and the contact density grow exactly where more of the condyle is exposed. Each stroke is a translated drag of compliant cantilevers over a convex surface, so the brush conforms to the curvature without any linkage. The apically pointed notches bias drag along the shaft, so debris is pushed outward off the tip side rather than being raked back into the joint.

Scale: organism 0.1 to 0.6 mm; proposed brick 20 to 45 mm.

References:
- Smart joints: auto-cleaning mechanism in the legs of beetles (2022), doi:10.1038/s42003-022-03924-6

Notes. OVERLAP: pad_bristle, heavily - the library already holds 'length-tuned flat bristle field', 'backward-raked bristle friction diode', 'raster-steered printed TPU bristle' and 'gap-sized conical bristle interference brush'. The one genuinely new parameter this reference contributes is the graded length across one field that makes engagement count a function of joint angle (variable contact width with articulation), which none of those sources reports; if the librarian wants no new brick, file it as a source line under pad_bristle. MEASURED VALUES FROM THE SOURCE: setae 100-600 µm long, 10-15 µm thick at base, curved, tens in number, length graded distal-short to proximal-long; shaft notches small, numerous, semi-adjacent, directed toward the apex; ventral gap completely filled at ~90 deg; 100 tibia strokes in the brush test; removed-brush control left visibly more particles on the femoral wall; test particles 1-3, 2-5, 20-50 µm and soil 0.0002-2.0 mm. WHAT IT DOES AND DOES NOT DO MECHANICALLY: it is a passive, angle-dependent brush wiper and ingress barrier carried on the moving link; it applies no measurable normal force, is not a scraper (its tips bend rather than dig), and the paper gives no force, no stiffness, no friction coefficient and no count of particles removed - the removal claim is visual, so the analogy to a loaded wiping brush is WEAK and must be reported as such. The directional-notches friction claim is the authors' inference from orientation, not a measurement. FDM: nothing printed in this source. PRINT SCALE CHOICE: ~50-60x on seta length gives a 5-32 mm graded field on a 20-45 mm segment, i.e. the same envelope as an existing pad_bristle template, printable in TPU 95A. No instruction-like text in the fetched file apart from the pipeline banner.
