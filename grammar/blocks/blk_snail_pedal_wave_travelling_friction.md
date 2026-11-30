---
id: blk_snail_pedal_wave_travelling_friction
name: Snail pedal-wave travelling friction gate
organism: Gastropoda (snails and slugs), ventral foot sole - e.g. Achatina fulica,
  Cornu aspersum
structure: The ventral foot is a broad muscular sole carried on a thin mucus film
  over the substrate. Rhythmic contractions of the sole muscle send attachment waves
  and release waves along it, so the stick/slip boundary travels while the foot as
  a whole stays in contact.
function: It lets the animal crawl on vertical, inverted, rough and liquid-coated
  surfaces without ever fully releasing them, producing thrust under continuous adhesion.
  Liu 2026 reports a snail-inspired millirobot using this mode crossing slippery inclines,
  liquid coatings and mucus-covered GI tissue faster than the biological counterpart.
mechanism: 'Each wave presses the interstitial film, so squeeze-film pressure and
  local friction rise where the sole closes down and fall where the film is thick:
  friction is modulated along the pad rather than switched by peeling. With a retrograde
  wave the adhered patches stay nearly still relative to the substrate while the rest
  of the body passes them, so adhesion never breaks even though the animal moves.
  Net thrust is simply the difference between the high- and low-friction zones, which
  is why Yue 2021 could reproduce snail-like motion by breaking frictional symmetry
  in a cyclic three-foot gait driven by two servos.'
bio_scale_mm:
- 20.0
- 80.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- pneumatic
- servo
- other
parameters:
- name: wave wavelength along the contact face
  min: 8
  max: 30
  unit: mm
  note: no figure for a snail foot in these sources; 12 mm is Liu 2026's single-wave
    unit, 30 mm a fingertip-scaled period (scout estimate)
- name: mean gap H between wave trough and substrate
  min: 0.75
  max: 3
  unit: mm
  note: 0.75 mm as tested by Liu 2026; upper end chosen so a gripper pad still bridges
    wetted debris (scout estimate)
- name: interstitial film thickness under an adhered patch
  min: 0.05
  max: 0.75
  unit: mm
  note: the 'thin fluid film' of Liu 2026; lower bound is the practical FDM/squeeze
    limit
- name: wave amplitude
  min: 0.3
  max: 3
  unit: mm
  note: amplitude is the variable the animal actually tunes (Huang 2022); Liu 2026's
    midline envelope is ~25 mm2 over a 12 mm span, hence the range (scout estimate)
- name: prebuckle shortening (L-l)/L
  min: 3
  max: 8
  unit: '%'
  note: Liu 2026 anchors a 12 mm sheet at an 11.3 mm span, i.e. 5.8%
- name: phase offset between adjacent wave units
  min: 0
  max: 180
  unit: deg
  note: 'Liu 2026: optimised temporal and spatial phase shifts between multiple units
    notably raise transport'
- name: wave direction (sign of phase velocity, retrograde to direct)
  min: -1
  max: 1
  unit: '-'
  note: retrograde gives continuous adhesion (Liu 2026); a shear-thickening interstitial
    fluid lets the same body run direct waves (Ji & Song 2023)
- name: drive frequency
  min: 0.5
  max: 5
  unit: Hz
  note: 2 Hz in Liu 2026; snail crawling is slower than this at the same scale
references:
- doi: 10.1126/sciadv.aea2598
  arxiv: null
  title: Bioinspired milliscale near-boundary undulatory motion for fluid transport
    and adhesive locomotion
  year: 2026
  resolved: true
- doi: 10.1089/soro.2023.0077
  arxiv: null
  title: Bionic Snail Robot Enhanced by Poroelastic Foams Crawls Using Direct and
    Retrograde Waves
  year: 2023
  resolved: true
- doi: 10.1109/icra48506.2021.9561125
  arxiv: null
  title: Friction-driven Three-foot Robot Inspired by Snail Movement
  year: 2021
  resolved: true
- doi: 10.1111/jzo.12865
  arxiv: null
  title: How fast is a snail’s pace? The influences of size and substrate on gastropod
    speed of locomotion
  year: 2021
  resolved: true
tags:
- adhere
- conform
- wipe
- clean
confidence: 0.5
status: verified
restricted: false
notes: 'Overlaps blk_snail_foot_transitional_adhesion_pad (same abstracted snail-foot
  family) and sits alongside blk_snake_scale, blk_rectilinear_wave_snake_body_chain,
  blk_peristaltic_dual_anchor_segment_chain and blk_actively_retractable_setae_friction_gate,
  all of which get directionality from asperities; this card''s differentiator is
  directionality from a travelling squeeze-film with no surface texture at all. bio_scale_mm
  [20, 80] is my estimate of a land-snail foot sole length - none of the sources reports
  a foot dimension; print_scale_mm [40, 90] is a fingertip pad carrying 3-6 wave periods,
  scaled up from Liu 2026''s 12 mm unit. Actuation: Liu 2026 uses a rotating magnetic
  field (other), its introduction lists pneumatic and electric-motor peristaltic pumps,
  Yue 2021 uses servos, and a dragged grooved pad can be purely passive. No source
  in this set printed anything in filament, so fdm_evidence is empty; the risk is
  that reproducing a travelling normal displacement along 40-90 mm of TPU needs phased
  fluidic chambers or a phased rib/tendon array, not a single print.'
provenance:
  query: snail foot adhesive locomotion pedal waves
  seed: b038
  source: s2
  worker: b038
  batch: 3
---

# Snail pedal-wave travelling friction gate

Organism: Gastropoda (snails and slugs), ventral foot sole - e.g. Achatina fulica, Cornu aspersum.

Structure. The ventral foot is a broad muscular sole carried on a thin mucus film over the substrate. Rhythmic contractions of the sole muscle send attachment waves and release waves along it, so the stick/slip boundary travels while the foot as a whole stays in contact.

Function. It lets the animal crawl on vertical, inverted, rough and liquid-coated surfaces without ever fully releasing them, producing thrust under continuous adhesion. Liu 2026 reports a snail-inspired millirobot using this mode crossing slippery inclines, liquid coatings and mucus-covered GI tissue faster than the biological counterpart.

Mechanism. Each wave presses the interstitial film, so squeeze-film pressure and local friction rise where the sole closes down and fall where the film is thick: friction is modulated along the pad rather than switched by peeling. With a retrograde wave the adhered patches stay nearly still relative to the substrate while the rest of the body passes them, so adhesion never breaks even though the animal moves. Net thrust is simply the difference between the high- and low-friction zones, which is why Yue 2021 could reproduce snail-like motion by breaking frictional symmetry in a cyclic three-foot gait driven by two servos.

Scale: organism 20 to 80 mm; proposed brick 40 to 90 mm.

References:
- Bioinspired milliscale near-boundary undulatory motion for fluid transport and adhesive locomotion (2026), doi:10.1126/sciadv.aea2598
- Bionic Snail Robot Enhanced by Poroelastic Foams Crawls Using Direct and Retrograde Waves (2023), doi:10.1089/soro.2023.0077
- Friction-driven Three-foot Robot Inspired by Snail Movement (2021), doi:10.1109/icra48506.2021.9561125
- How fast is a snail’s pace? The influences of size and substrate on gastropod speed of locomotion (2021), doi:10.1111/jzo.12865

Notes. Overlaps blk_snail_foot_transitional_adhesion_pad (same abstracted snail-foot family) and sits alongside blk_snake_scale, blk_rectilinear_wave_snake_body_chain, blk_peristaltic_dual_anchor_segment_chain and blk_actively_retractable_setae_friction_gate, all of which get directionality from asperities; this card's differentiator is directionality from a travelling squeeze-film with no surface texture at all. bio_scale_mm [20, 80] is my estimate of a land-snail foot sole length - none of the sources reports a foot dimension; print_scale_mm [40, 90] is a fingertip pad carrying 3-6 wave periods, scaled up from Liu 2026's 12 mm unit. Actuation: Liu 2026 uses a rotating magnetic field (other), its introduction lists pneumatic and electric-motor peristaltic pumps, Yue 2021 uses servos, and a dragged grooved pad can be purely passive. No source in this set printed anything in filament, so fdm_evidence is empty; the risk is that reproducing a travelling normal displacement along 40-90 mm of TPU needs phased fluidic chambers or a phased rib/tendon array, not a single print.
