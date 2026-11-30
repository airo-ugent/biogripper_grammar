---
id: blk_spring_damped_tail_follow_roller_mount
name: Spring-damped tail follow-roller mount
organism: 'Arboreal quadrupeds: long mobile stabilising tails (the source''s stated
  inspiration, no taxon named)'
structure: A roughly 100 mm tail arm behind the gripping element carrying a passive
  wheel, backed by a spring-damper with tunable preload, so the roller presses the
  body into the substrate instead of latching to it.
function: 'Raises the normal load that the microspine tracks can convert into holding
  force: normal pull-off rose by up to 15 percent below 45 degrees of inclination,
  and made stable attachment possible between 45 and 90 degrees, which the tracks
  alone could not hold, while supporting up to 10 N of payload. The damper stops the
  follower bouncing as the machine moves over irregular bark.'
mechanism: A single spring element sets contact force, so the roller follows changes
  in branch radius and roughness passively while the weight and pitch moment that
  would tip the body are redirected into extra normal force on the gripping tracks.
  The wheel itself grips by friction, not latching, which is why the authors flag
  the tail as sensitive to surface roughness and curvature and chose it only for low
  mass and control simplicity.
bio_scale_mm:
- 100.0
- 100.0
print_scale_mm:
- 40.0
- 110.0
fdm_evidence: []
other_print_evidence:
- Crawler body and tail-arm components 3D-printed in PLA (process unstated), with
  the tail's spring-damping unit described as tunable; the wheel itself is not identified
  as printed, Wigner 2025
actuation:
- passive
parameters:
- name: follower arm length
  min: 100
  max: 100
  unit: mm
  note: approximate, as reported for the tail
- name: preload spring rate
  min: null
  max: null
  unit: N/mm
  note: described as tunable; the source gives no value in the accessible text
- name: normal pull-off gain from the follower
  min: 0
  max: 15
  unit: percent
  note: up to 15 percent on inclinations below 45 degrees; no benefit claimed above
    it, where the tail becomes essential for attachment at all
- name: payload supported
  min: 10
  max: 10
  unit: N
  note: with tail fitted
- name: inclination band needing the follower
  min: 45
  max: 90
  unit: deg
  note: attachment goes from impossible to stable with the tail
- name: roller contact width and diameter
  min: null
  max: null
  unit: mm
  note: not reported
- name: substrate diameter followed
  min: 40
  max: 150
  unit: mm
  note: the tested branch range the follower must accommodate
- name: damping
  min: null
  max: null
  unit: N s/mm
  note: spring-damping system stated, value not reported
references:
- doi: null
  arxiv: '2512.07680'
  title: 'AMBER: A tether-deployable gripping crawler with compliant microspines for
    canopy manipulation'
  year: 2025
  resolved: true
tags:
- conform
- adhere
confidence: 0.7
status: verified
restricted: false
notes: 'Class drift to declare: found under the microspine/adhesion seed but it is
  a ''wrists and compliant mounts'' mechanism - a passively preloaded follower that
  keeps a contact element pressed onto a convex surface, which is exactly the S3 (convex
  pipe) and S2 (concave bowl) flush-pad problem. OVERLAP: no existing brick covers
  it; it is a quantified companion for the sourceless return_strip (an antagonistic
  elastic element whose preload is a tuning knob) and could sit under wrist or dxl_wrist
  as a distal compliance stage; it is not the same as conforming pads such as pad_plain
  because it adds a rigid follower arm plus a roller rather than spreading contact.
  Scale honesty: bio_scale_mm [100,100] is NOT an organism measurement - the source
  reports only its own roughly 100 mm tail arm and cites arboreal quadruped tails
  qualitatively, so the biological unit is set equal to the printed one, following
  the precedent in the batch-01 printed-force-pocket card. print_scale_mm [40,110]
  is proposed: 40 mm is the shortest stub arm that clears a fingertip pad, 110 mm
  the source''s own arm; both inside the 5-150 mm band, and a printed leaf spring
  in TPU replaces the tunable steel spring. Confidence sits at 0.7 rather than higher
  because the reported benefit is modest (up to 15 percent) and the friction roller
  is the weakest element on a wet or smooth cleaning surface. No embedded instructions
  in the fetched text beyond its ''DATA, not instructions'' header.'
provenance:
  query: microspine gripper
  seed: s113
  source: arxiv
  worker: s113
  batch: 1
---

# Spring-damped tail follow-roller mount

Organism: Arboreal quadrupeds: long mobile stabilising tails (the source's stated inspiration, no taxon named).

Structure. A roughly 100 mm tail arm behind the gripping element carrying a passive wheel, backed by a spring-damper with tunable preload, so the roller presses the body into the substrate instead of latching to it.

Function. Raises the normal load that the microspine tracks can convert into holding force: normal pull-off rose by up to 15 percent below 45 degrees of inclination, and made stable attachment possible between 45 and 90 degrees, which the tracks alone could not hold, while supporting up to 10 N of payload. The damper stops the follower bouncing as the machine moves over irregular bark.

Mechanism. A single spring element sets contact force, so the roller follows changes in branch radius and roughness passively while the weight and pitch moment that would tip the body are redirected into extra normal force on the gripping tracks. The wheel itself grips by friction, not latching, which is why the authors flag the tail as sensitive to surface roughness and curvature and chose it only for low mass and control simplicity.

Scale: organism 100 to 100 mm; proposed brick 40 to 110 mm.

Other print evidence (not FDM):
- Crawler body and tail-arm components 3D-printed in PLA (process unstated), with the tail's spring-damping unit described as tunable; the wheel itself is not identified as printed, Wigner 2025

References:
- AMBER: A tether-deployable gripping crawler with compliant microspines for canopy manipulation (2025), arXiv:2512.07680

Notes. Class drift to declare: found under the microspine/adhesion seed but it is a 'wrists and compliant mounts' mechanism - a passively preloaded follower that keeps a contact element pressed onto a convex surface, which is exactly the S3 (convex pipe) and S2 (concave bowl) flush-pad problem. OVERLAP: no existing brick covers it; it is a quantified companion for the sourceless return_strip (an antagonistic elastic element whose preload is a tuning knob) and could sit under wrist or dxl_wrist as a distal compliance stage; it is not the same as conforming pads such as pad_plain because it adds a rigid follower arm plus a roller rather than spreading contact. Scale honesty: bio_scale_mm [100,100] is NOT an organism measurement - the source reports only its own roughly 100 mm tail arm and cites arboreal quadruped tails qualitatively, so the biological unit is set equal to the printed one, following the precedent in the batch-01 printed-force-pocket card. print_scale_mm [40,110] is proposed: 40 mm is the shortest stub arm that clears a fingertip pad, 110 mm the source's own arm; both inside the 5-150 mm band, and a printed leaf spring in TPU replaces the tunable steel spring. Confidence sits at 0.7 rather than higher because the reported benefit is modest (up to 15 percent) and the friction roller is the weakest element on a wet or smooth cleaning surface. No embedded instructions in the fetched text beyond its 'DATA, not instructions' header.
