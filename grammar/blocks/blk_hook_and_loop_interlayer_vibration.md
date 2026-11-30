---
id: blk_hook_and_loop_interlayer_vibration
name: Hook-and-loop interlayer vibration damper
organism: None new; commercial mushroom-stem interlock tape, whose stated inspiration
  is burdock seed and spider leg
structure: A 2.6-4.8 mm thick layer of flexible stalks with enlarged heads on both
  faces, interlocked head-to-head over a 20 x 30 mm footprint, acting as the joint
  between two structure members instead of a bolt.
function: Carries the members together while dissipating their relative vibration
  as dry friction between stalks, so it suppresses buzz/squeak/rattle transmission.
  Translated to the gripper it is a damped mount between a fingertip pad and its backing
  that stays removable.
mechanism: 'Under cyclic load the engaged heads rub, so the interface behaves as a
  translational spring with a large structural loss factor; more vibration amplitude
  recruits more contacting stalks, which enlarges the hysteresis loop and the dissipation.
  Stiffness is deliberately non-monotonic with compression: maximum when fully crushed,
  dropping as deformed stalks unfold, rising again when the heads re-engage at about
  1.8 mm elongation, then collapsing once they separate. Measured damping ratio 0.405
  for the fastener layer against 0.087 EPDM and 0.056 EPS at the same 100 Hz.'
bio_scale_mm:
- 2.6
- 4.8
print_scale_mm:
- 20.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: interlayer thickness
  min: 2.6
  max: 4.8
  unit: mm
  note: 2.6 mm fully crushed, 4.8 mm just before detachment; this is the working range
    of the joint
- name: working elongation
  min: 0
  max: 2.0
  unit: mm
  note: stiffness falls to the first 1.0 mm, recovers to 1.6 mm, rises slightly at
    1.8 mm, then collapses
- name: head re-engagement elongation
  min: 1.8
  max: 1.8
  unit: mm
  note: where interlocked heads take load again and loss factor steps 0.3 -> 0.6
- name: loss factor
  min: 0.3
  max: 0.6
  unit: '-'
  note: averaged over 100-1600 Hz, essentially independent of compression state
- name: damping ratio
  min: 0.405
  max: 0.405
  unit: '-'
  note: from the hysteresis loop at 100 Hz; EPS 0.056 and EPDM 0.087 for the same
    thickness
- name: patch size
  min: 20
  max: 30
  unit: mm
  note: 20 x 30 mm specimen at 250 mm along a 400 x 30 x 20 mm aluminium cantilever
- name: frequency band
  min: 100
  max: 1600
  unit: Hz
  note: range over which the dynamic stiffness and loss factor were extracted by wave-propagation
    fitting
references:
- doi: 10.1038/s41598-022-23946-8
  arxiv: null
  title: Use of probabilistic fastener velcro as a friction-induced vibration damping
    treatment
  year: 2022
  resolved: true
- doi: 10.1088/0964-1726/20/8/085027
  arxiv: null
  title: Velcro-like fasteners based on NiTi micro-hook arrays
  year: 2011
  resolved: true
tags:
- lock
- stiffen
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'No overlap found: searching the library for damper/damping/loss-factor names
  returns only a flow-restricted biped joint damper, a friction-ridge tactile skin
  and a vibration-fluidized granular tip, none of them an interlocked-stem friction
  layer. Vokoun 2011''s abstract independently claims impact absorption and vibration
  damping for superelastic hook arrays, which is why it is cited as corroboration.
  Evidence lists are empty because the test article is a bought 3M Dual-Lock SJ3550
  polyolefin tape, not a print, and no printing was involved. Print_scale_mm 20-60
  mm chosen as a pad-to-backing interlayer sized to the fingertip it carries; a TPU-printed
  stem layer 2.6-4.8 mm thick with enlarged heads is the natural brick, and the loss
  factor 0.3-0.6 gives the curator a target to beat versus a printed foam pad. Confidence
  docked because the damping comes from many stalks rubbing, which needs a printed
  head that survives repeated micro-slip.'
provenance:
  query: hook and loop fastener mechanics
  seed: ro007
  source: openalex
  worker: ro007
  batch: 3
---

# Hook-and-loop interlayer vibration damper

Organism: None new; commercial mushroom-stem interlock tape, whose stated inspiration is burdock seed and spider leg.

Structure. A 2.6-4.8 mm thick layer of flexible stalks with enlarged heads on both faces, interlocked head-to-head over a 20 x 30 mm footprint, acting as the joint between two structure members instead of a bolt.

Function. Carries the members together while dissipating their relative vibration as dry friction between stalks, so it suppresses buzz/squeak/rattle transmission. Translated to the gripper it is a damped mount between a fingertip pad and its backing that stays removable.

Mechanism. Under cyclic load the engaged heads rub, so the interface behaves as a translational spring with a large structural loss factor; more vibration amplitude recruits more contacting stalks, which enlarges the hysteresis loop and the dissipation. Stiffness is deliberately non-monotonic with compression: maximum when fully crushed, dropping as deformed stalks unfold, rising again when the heads re-engage at about 1.8 mm elongation, then collapsing once they separate. Measured damping ratio 0.405 for the fastener layer against 0.087 EPDM and 0.056 EPS at the same 100 Hz.

Scale: organism 2.6 to 4.8 mm; proposed brick 20 to 60 mm.

References:
- Use of probabilistic fastener velcro as a friction-induced vibration damping treatment (2022), doi:10.1038/s41598-022-23946-8
- Velcro-like fasteners based on NiTi micro-hook arrays (2011), doi:10.1088/0964-1726/20/8/085027

Notes. No overlap found: searching the library for damper/damping/loss-factor names returns only a flow-restricted biped joint damper, a friction-ridge tactile skin and a vibration-fluidized granular tip, none of them an interlocked-stem friction layer. Vokoun 2011's abstract independently claims impact absorption and vibration damping for superelastic hook arrays, which is why it is cited as corroboration. Evidence lists are empty because the test article is a bought 3M Dual-Lock SJ3550 polyolefin tape, not a print, and no printing was involved. Print_scale_mm 20-60 mm chosen as a pad-to-backing interlayer sized to the fingertip it carries; a TPU-printed stem layer 2.6-4.8 mm thick with enlarged heads is the natural brick, and the loss factor 0.3-0.6 gives the curator a target to beat versus a printed foam pad. Confidence docked because the damping comes from many stalks rubbing, which needs a printed head that survives repeated micro-slip.
