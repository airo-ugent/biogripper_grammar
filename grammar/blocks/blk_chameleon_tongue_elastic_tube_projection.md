---
id: blk_chameleon_tongue_elastic_tube_projection
name: Chameleon tongue elastic-tube projection
organism: Chamaeleonidae (chameleon), projectile tongue body that elongates off the
  hyoid
structure: A compact, highly stretchable tongue built as nested elastic layers, driven
  by an elastic-energy storage-and-release stage rather than by muscle shortening
  distance. Robotic versions copy this as a multi-layer elastic nested tube, a sliding
  catapult, or a wind-up torsion spring with an active clutch that decides when and
  where the stored energy is released.
function: Launches the tongue tip at prey up to about 1.5 body lengths away, sticks
  or claws it, and hauls it back; the reach is bought with a very fast, very high-acceleration
  extension of a soft appendage.
mechanism: Energy is stored slowly (spring wind-up, elastic layer stretch, or magnetic
  field) and released in a short burst, so a soft telescoping probe accelerates to
  several m/s without a motor travelling the stroke. A clutch or latch gates the release
  and can re-route the same stored energy into retraction, so one compliant element
  does both throw and pull-back.
bio_scale_mm:
- 60.0
- 300.0
print_scale_mm:
- 40.0
- 120.0
fdm_evidence: []
other_print_evidence:
- flexible electromagnetic manipulator with a magnetic tube, fabrication process unstated,
  Kan 2020
- Snatcher shooting/retracting manipulator prototype (120 x 85 x 85 mm, 117.48 g),
  process unstated, Lee 2020
- sliding-catapult soft shooting manipulator prototype, process unstated, Chen 2020
actuation:
- other
- passive
parameters:
- name: projectile_stroke_mm
  min: 40
  max: 520
  unit: mm
  note: 520 mm (52 cm) projected length reported by Chen 2020; the 40 mm end is a
    brick-scale version
- name: nested_elastic_layers
  min: 2
  max: 4
  unit: count
  note: '''multi-layer elastic nested structure'' (Zheng 2018) gives no count; 2-4
    proposed for a print'
- name: launch_velocity_m_s
  min: 5.7
  max: 8.1
  unit: m/s
  note: 5.7 m/s catapult (Chen 2020); 8.1 m/s electromagnetic (Kan 2020)
- name: launch_acceleration_m_s2
  min: 500
  max: 627
  unit: m/s^2
  note: 627 m/s^2 at 360 V (Kan 2020); biology up to 500 m/s^2 (Zheng 2018)
- name: payload_mass_g
  min: 0.2
  max: 30
  unit: g
  note: 0.20 g leaf and 6.19 g dried tofu captured (Chen 2020); 30 g snatched (Lee
    2020)
- name: snatch_range_mm
  min: 800
  max: 800
  unit: mm
  note: 30 g mass at 0.8 m reached in 600 ms (Lee 2020)
- name: cycle_time_ms
  min: 600
  max: 600
  unit: ms
  note: shoot-and-retract event reported by Lee 2020
- name: energy_source
  min: null
  max: null
  unit: null
  note: wind-up spring + active clutch (Lee 2020) / Maxwell-stress magnetic tube at
    360 V (Kan 2020) / nested elastic storage (Zheng 2018); a printed brick can only
    carry the latch and guide, not the source
references:
- doi: 10.1109/robio.2018.8664861
  arxiv: null
  title: Dynamic Analysis of Elastic Projecting Robot inspired by Chameleon Tongue
  year: 2018
  resolved: true
- doi: 10.1109/lra.2020.3005128
  arxiv: null
  title: A Chameleon Tongue Inspired Shooting Manipulator With Vision-Based Localization
    and Preying
  year: 2020
  resolved: true
- doi: 10.1109/lra.2020.3010744
  arxiv: null
  title: 'Snatcher: A Highly Mobile Chameleon-Inspired Shooting and Rapidly Retracting
    Manipulator'
  year: 2020
  resolved: true
- doi: 10.1088/1748-3190/aba444
  arxiv: null
  title: Flexible electromagnetic capturer with a rapid ejection feature inspired
    by a biological ballistic tongue
  year: 2020
  resolved: true
tags:
- reach
- capture
- grasp
confidence: 0.35
status: verified
restricted: false
notes: 'Measured values reported: projection distance up to 1.5 body lengths and acceleration
  up to 500 m/s^2 (biology, Zheng 2018); 52 cm stroke at 5.7 m/s (Chen 2020); 8.1
  m/s and 627 m/s^2 at 360 V (Kan 2020); 120 x 85 x 85 mm, 117.48 g device, 30 g payload
  at 0.8 m within 600 ms (Lee 2020). bio_scale_mm [60, 300] is a derived estimate:
  the sources give distance in body lengths, never mm. print_scale_mm [40, 120] is
  a reach-segment length proposed from the library''s finger/segment spans (vertebra
  height 6-30 mm, log_spiral length 40-120 mm) because no source prints one. No abstract
  mentions FDM, FFF or a filament printer, so fdm_evidence is empty. Overlap: no library
  brick covers ballistic reach; nearest are tip_bistable (a snap, not a projection
  - not restated) and the log_spiral/vertebra segment chains. Doubt driving confidence
  0.35: TPU/PETG/PLA at 5-150 mm cannot store the energy for m/s projection, so the
  printable content is the snap-through release latch, the clutch pawl and a compliant
  guide sleeve for an external spring, plus a soft telescoping probe; the throw itself
  needs metal spring or electromagnetic hardware.'
provenance:
  query: chameleon tongue inspired gripper
  seed: c010
  source: s2
  worker: c010
  batch: 4
---

# Chameleon tongue elastic-tube projection

Organism: Chamaeleonidae (chameleon), projectile tongue body that elongates off the hyoid.

Structure. A compact, highly stretchable tongue built as nested elastic layers, driven by an elastic-energy storage-and-release stage rather than by muscle shortening distance. Robotic versions copy this as a multi-layer elastic nested tube, a sliding catapult, or a wind-up torsion spring with an active clutch that decides when and where the stored energy is released.

Function. Launches the tongue tip at prey up to about 1.5 body lengths away, sticks or claws it, and hauls it back; the reach is bought with a very fast, very high-acceleration extension of a soft appendage.

Mechanism. Energy is stored slowly (spring wind-up, elastic layer stretch, or magnetic field) and released in a short burst, so a soft telescoping probe accelerates to several m/s without a motor travelling the stroke. A clutch or latch gates the release and can re-route the same stored energy into retraction, so one compliant element does both throw and pull-back.

Scale: organism 60 to 300 mm; proposed brick 40 to 120 mm.

Other print evidence (not FDM):
- flexible electromagnetic manipulator with a magnetic tube, fabrication process unstated, Kan 2020
- Snatcher shooting/retracting manipulator prototype (120 x 85 x 85 mm, 117.48 g), process unstated, Lee 2020
- sliding-catapult soft shooting manipulator prototype, process unstated, Chen 2020

References:
- Dynamic Analysis of Elastic Projecting Robot inspired by Chameleon Tongue (2018), doi:10.1109/robio.2018.8664861
- A Chameleon Tongue Inspired Shooting Manipulator With Vision-Based Localization and Preying (2020), doi:10.1109/lra.2020.3005128
- Snatcher: A Highly Mobile Chameleon-Inspired Shooting and Rapidly Retracting Manipulator (2020), doi:10.1109/lra.2020.3010744
- Flexible electromagnetic capturer with a rapid ejection feature inspired by a biological ballistic tongue (2020), doi:10.1088/1748-3190/aba444

Notes. Measured values reported: projection distance up to 1.5 body lengths and acceleration up to 500 m/s^2 (biology, Zheng 2018); 52 cm stroke at 5.7 m/s (Chen 2020); 8.1 m/s and 627 m/s^2 at 360 V (Kan 2020); 120 x 85 x 85 mm, 117.48 g device, 30 g payload at 0.8 m within 600 ms (Lee 2020). bio_scale_mm [60, 300] is a derived estimate: the sources give distance in body lengths, never mm. print_scale_mm [40, 120] is a reach-segment length proposed from the library's finger/segment spans (vertebra height 6-30 mm, log_spiral length 40-120 mm) because no source prints one. No abstract mentions FDM, FFF or a filament printer, so fdm_evidence is empty. Overlap: no library brick covers ballistic reach; nearest are tip_bistable (a snap, not a projection - not restated) and the log_spiral/vertebra segment chains. Doubt driving confidence 0.35: TPU/PETG/PLA at 5-150 mm cannot store the energy for m/s projection, so the printable content is the snap-through release latch, the clutch pawl and a compliant guide sleeve for an external spring, plus a soft telescoping probe; the throw itself needs metal spring or electromagnetic hardware.
