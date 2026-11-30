---
id: blk_switched_surface_friction_anchor_band
name: Switched-surface friction anchor band
organism: Lumbricus terrestris (nightcrawler) retractable setae, abstracted into a
  contact-material switch
structure: A silicone-rubber bladder confined inside a smooth hard 3D-printed casing
  whose edges stand proud of the rubber; the casing edges and the rubber skin are
  the two possible contact surfaces.
function: Gives each body module two discrete traction states, the robotic equivalent
  of protruded and retracted setae, so a worm-like robot can crawl forward or backward
  on flat and inclined platforms by friction alone.
mechanism: Inflated, the rubber skin reaches the ground and produces high friction;
  deflated, only the smooth hard casing edges touch and the module slides, so friction
  is switched by swapping the contacting material pair instead of deflecting teeth.
  A controllability analysis shows the body cannot move at all without friction, which
  makes the ratio between the two states the governing design number. Normal load
  stays roughly constant, so the switching is clean and independent of grasp force.
bio_scale_mm:
- 4.0
- 8.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Hard smooth casings that constrain the anchoring actuators and act as the low-friction
  contact surface, 3D-printed with process and material unstated, Ge 2017 and Ge 2019
actuation:
- pneumatic
- host_jaw
- passive
parameters:
- name: low-friction contact pair
  min: null
  max: null
  unit: null
  note: 'deflated state: printed hard casing edge on the surface; the source names
    Teflon on steel as its low end but the numeric mu is lost in the truncated full
    text'
- name: high-friction contact pair
  min: null
  max: null
  unit: null
  note: 'inflated state: silicone rubber on the surface; the source names rubber as
    the high end'
- name: anchor modules
  min: 2
  max: 2
  unit: count
  note: one at each end of the two-metamere body
- name: friction states per module
  min: 2
  max: 2
  unit: count
  note: square-wave switching between a small positive mu and a larger one, normal
    force held constant
- name: casing edge proudness
  min: 1
  max: 4
  unit: mm
  note: not given; proposed relief so the deflated skin cannot touch the surface
- name: radial inflation travel
  min: 1
  max: 5
  unit: mm
  note: not given; proposed stroke to carry the rubber past the casing edges
references:
- doi: null
  arxiv: '1707.04084'
  title: An earthworm-inspired soft crawling robot controlled by friction
  year: 2017
  resolved: true
- doi: 10.1088/1748-3190/aae7bb
  arxiv: null
  title: An earthworm-inspired friction-controlled soft robot capable of bidirectional
    locomotion
  year: 2019
  resolved: true
tags:
- lock
- grasp
- wipe
confidence: 0.75
status: verified
restricted: false
notes: 'Overlaps blk_actively_retractable_setae_friction_gate (same job, opposite
  route: this one swaps which material touches the surface, so there are no compliant
  teeth to clog with lint or cleaning media) and blk_load_switched_roller_and_pad_friction_fingertip.
  Adds the controllability argument - with zero friction the body cannot be positioned
  at all - which is a useful sizing rule for a two-state friction band, and the printed-casing
  evidence. bio_scale_mm is the worm metamere, not reported by the source; estimate.
  A gripper version in PETG casing over a TPU bladder is this scout''s transfer; the
  source is a flat-surface crawler, and its pneumatics must be replaced by the host
  jaw or a tendon for a tool. Numeric mu bounds were stripped out of the fetched HTML,
  so they are left null rather than guessed.'
provenance:
  query: earthworm setae anisotropic friction
  seed: b039
  source: s2
  worker: b039
  batch: 3
---

# Switched-surface friction anchor band

Organism: Lumbricus terrestris (nightcrawler) retractable setae, abstracted into a contact-material switch.

Structure. A silicone-rubber bladder confined inside a smooth hard 3D-printed casing whose edges stand proud of the rubber; the casing edges and the rubber skin are the two possible contact surfaces.

Function. Gives each body module two discrete traction states, the robotic equivalent of protruded and retracted setae, so a worm-like robot can crawl forward or backward on flat and inclined platforms by friction alone.

Mechanism. Inflated, the rubber skin reaches the ground and produces high friction; deflated, only the smooth hard casing edges touch and the module slides, so friction is switched by swapping the contacting material pair instead of deflecting teeth. A controllability analysis shows the body cannot move at all without friction, which makes the ratio between the two states the governing design number. Normal load stays roughly constant, so the switching is clean and independent of grasp force.

Scale: organism 4 to 8 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- Hard smooth casings that constrain the anchoring actuators and act as the low-friction contact surface, 3D-printed with process and material unstated, Ge 2017 and Ge 2019

References:
- An earthworm-inspired soft crawling robot controlled by friction (2017), arXiv:1707.04084
- An earthworm-inspired friction-controlled soft robot capable of bidirectional locomotion (2019), doi:10.1088/1748-3190/aae7bb

Notes. Overlaps blk_actively_retractable_setae_friction_gate (same job, opposite route: this one swaps which material touches the surface, so there are no compliant teeth to clog with lint or cleaning media) and blk_load_switched_roller_and_pad_friction_fingertip. Adds the controllability argument - with zero friction the body cannot be positioned at all - which is a useful sizing rule for a two-state friction band, and the printed-casing evidence. bio_scale_mm is the worm metamere, not reported by the source; estimate. A gripper version in PETG casing over a TPU bladder is this scout's transfer; the source is a flat-surface crawler, and its pneumatics must be replaced by the host jaw or a tendon for a tool. Numeric mu bounds were stripped out of the fetched HTML, so they are left null rather than guessed.
