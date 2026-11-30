---
id: blk_bristle_anchor_rings_in_a_bore
name: Bristle anchor rings in a bore
organism: Earthworm (Annelida) in a burrow; robotic pipe crawler
structure: Two bands of outward-angled flexible bristles on an elongated body, one
  near the head and one near the tail, each band bearing on the wall of the tube it
  lives in. Lin's crawler puts these bristles at head and tail specifically for anisotropic
  friction; Das's printed worm ran the same kind of band inside a confined pipe.
function: In the worm these bands are the only grip on the burrow, stopping the body
  being pushed backwards while a segment elongates. For a gripper this is a cleaning
  tip that presses outward in a tube or seam, so it can be pushed in and pulled out
  freely but resists being driven backwards.
mechanism: 'Outward-flared cantilever bristles form a circumferential friction ratchet:
  moving along the bore one way flattens them, the other way loads their tips into
  the wall, so anchoring force grows with the axial load instead of needing radial
  clamping. Lin''s crawler carried a 12 g battery at 48.5 mm/s horizontally and 13
  mm/s vertically (55 and 16.3 body lengths per minute), i.e. the two passive bands
  held against gravity with no radial actuator, and retrograde waves were the faster
  gait.'
bio_scale_mm:
- 48.0
- 53.0
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence:
- 3D-printed peristaltic modules with setae locomoting inside a confined pipe, process/filament
  not stated, Das 2026
actuation:
- passive
- host_jaw
parameters:
- name: bore diameter engaged
  min: 20
  max: 60
  unit: mm
  note: Lin does not report its pipe diameter; range proposed for tube and seam cleaning
    bricks
- name: bristle length
  min: 3
  max: 12
  unit: mm
  note: not source-reported; chosen so the bristle reaches past typical pipe scale
    and still flexes in TPU
- name: bristle diameter
  min: 0.8
  max: 3
  unit: mm
  note: above the 0.4 mm printed-feature floor in this seed, so a radial bristle survives
    push-out loads
- name: outward flare angle
  min: 20
  max: 60
  unit: deg
  note: sources say anisotropic/angled bristles without a number; proposed range
- name: anchor bands per body
  min: 2
  max: 2
  unit: count
  note: Lin places them at head and tail; the printed worm uses one ventral band per
    segment
- name: carried payload
  min: 12
  max: 12
  unit: g
  note: onboard battery mass supported horizontally and vertically, Lin 2025
- name: axial travel speed
  min: 13
  max: 48.5
  unit: mm/s
  note: vertical and horizontal crawling with the bristle anchors engaged, Lin 2025
- name: body length of the anchor pair
  min: 48
  max: 53
  unit: mm
  note: derived from Lin's speed and body-length-per-minute figures, not stated directly
references:
- doi: 10.1088/1748-3190/adedeb
  arxiv: null
  title: Bioinspired untethered electromagnetic pipe-crawling robot
  year: 2025
  resolved: true
- doi: 10.1038/s44182-026-00100-4
  arxiv: null
  title: Locomotion analysis of a 3D printed electronics-free peristaltic soft robot
  year: 2026
  resolved: true
tags:
- reach
- lock
- clean
- capture
confidence: 0.75
status: parked
restricted: false
notes: 'OVERLAP: none directly - pad_scales, pad_bristle and the two setae cards in
  this batch are all planar/ventral pads pressed onto an outer surface, whereas this
  is an outward-facing annular bristle array, so it also serves the ''reach into narrow
  spaces'' class as a passive anchor. The lock is friction-based and load-proportional,
  which is a different principle from the library''s form-closure locks (intervertebral
  boss-and-recess, bird tendon lock), so it should not be merged with them. CHOSEN
  PRINT SCALE: 20-60 mm ring outer diameter, a size bracket spanning pipes and seams
  a cobot cleaning arm can enter; the printed sources give body and module lengths
  (about 50 mm robot, four modules) but no bristle dimensions. bio_scale_mm [48, 53]
  is computed from Lin''s own pair of figures (48.5 mm/s at 55 body lengths/min; 13
  mm/s at 16.3 body lengths/min), so it is a derived robot dimension rather than an
  organism measurement - Lin''s abstract reports no earthworm size. Lin gives no printing
  process, so its only entry sits in other_print_evidence-free form: the ring''s printed
  evidence comes from Das''s pipe trial, whose process is likewise unstated. Doubt
  to flag: bristle wear against hard pipe walls is the failure mode and no source
  measures it.'
provenance:
  query: bristlebot printed bristles locomotion
  seed: s089
  source: s2
  worker: s089
  batch: 1
---

# Bristle anchor rings in a bore

Organism: Earthworm (Annelida) in a burrow; robotic pipe crawler.

Structure. Two bands of outward-angled flexible bristles on an elongated body, one near the head and one near the tail, each band bearing on the wall of the tube it lives in. Lin's crawler puts these bristles at head and tail specifically for anisotropic friction; Das's printed worm ran the same kind of band inside a confined pipe.

Function. In the worm these bands are the only grip on the burrow, stopping the body being pushed backwards while a segment elongates. For a gripper this is a cleaning tip that presses outward in a tube or seam, so it can be pushed in and pulled out freely but resists being driven backwards.

Mechanism. Outward-flared cantilever bristles form a circumferential friction ratchet: moving along the bore one way flattens them, the other way loads their tips into the wall, so anchoring force grows with the axial load instead of needing radial clamping. Lin's crawler carried a 12 g battery at 48.5 mm/s horizontally and 13 mm/s vertically (55 and 16.3 body lengths per minute), i.e. the two passive bands held against gravity with no radial actuator, and retrograde waves were the faster gait.

Scale: organism 48 to 53 mm; proposed brick 20 to 60 mm.

Other print evidence (not FDM):
- 3D-printed peristaltic modules with setae locomoting inside a confined pipe, process/filament not stated, Das 2026

References:
- Bioinspired untethered electromagnetic pipe-crawling robot (2025), doi:10.1088/1748-3190/adedeb
- Locomotion analysis of a 3D printed electronics-free peristaltic soft robot (2026), doi:10.1038/s44182-026-00100-4

Notes. OVERLAP: none directly - pad_scales, pad_bristle and the two setae cards in this batch are all planar/ventral pads pressed onto an outer surface, whereas this is an outward-facing annular bristle array, so it also serves the 'reach into narrow spaces' class as a passive anchor. The lock is friction-based and load-proportional, which is a different principle from the library's form-closure locks (intervertebral boss-and-recess, bird tendon lock), so it should not be merged with them. CHOSEN PRINT SCALE: 20-60 mm ring outer diameter, a size bracket spanning pipes and seams a cobot cleaning arm can enter; the printed sources give body and module lengths (about 50 mm robot, four modules) but no bristle dimensions. bio_scale_mm [48, 53] is computed from Lin's own pair of figures (48.5 mm/s at 55 body lengths/min; 13 mm/s at 16.3 body lengths/min), so it is a derived robot dimension rather than an organism measurement - Lin's abstract reports no earthworm size. Lin gives no printing process, so its only entry sits in other_print_evidence-free form: the ring's printed evidence comes from Das's pipe trial, whose process is likewise unstated. Doubt to flag: bristle wear against hard pipe walls is the failure mode and no source measures it.
