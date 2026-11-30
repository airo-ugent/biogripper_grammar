---
id: blk_compliant_backed_scraper_lip_patchwise
name: Compliant-backed scraper lip, patchwise dislodgement
organism: none (scraper edge set into a compliant backing pad)
structure: A stiff scraping edge held in an elastomer pad so the edge can tilt and
  sink locally, presenting a short line of contact that conforms to a cylindrical
  wall instead of bridging it.
function: Clears a deposit whose hardness, cohesion and thickness vary from patch
  to patch in one pass, without shoving the thin-walled container out of its rack.
mechanism: 'The robotic version models the sample as a cloud of spheres, each with
  its own dislodgement-force threshold generated procedurally with Perlin noise, and
  a high-level learner adjusts the commanded contact wrench patch by patch under a
  low-level Cartesian impedance controller. Compliance performs the same job in hardware:
  over a stubborn patch the backing deflects and local edge load rises, over a weak
  patch the edge floats, so one commanded preload spans a range of thresholds. Keeping
  the edge on a compliant mount also decouples peak load from container displacement,
  which is the failure mode both scraping papers penalise.'
bio_scale_mm:
- 5.0
- 20.0
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
parameters:
- name: backing_thickness_mm
  min: 2
  max: 6
  unit: mm
  note: 'PROPOSED: TPU backing depth that gives the edge a millimetre or two of float.'
- name: edge_protrusion_mm
  min: 1
  max: 4
  unit: mm
  note: 'PROPOSED: stiff edge standing out of the backing; sources give no geometry.'
- name: lip_tilt_free_angle_deg
  min: 5
  max: 15
  unit: deg
  note: 'PROPOSED: local tilt the backing allows so the edge follows a cylinder.'
- name: patch_dislodgement_threshold_N
  min: null
  max: null
  unit: N
  note: 'SOURCE CONCEPT ONLY: every modelled sphere has a unique dislodgement-force
    threshold; the magnitude is not reported in the abstract.'
- name: improvement_over_fixed_wrench_pct
  min: 10.9
  max: 10.9
  unit: '%'
  note: 'SOURCE: the learned adaptive policy beats a fixed-wrench baseline by 10.9%
    on average across five material setups (Cetin 2026). Not a removal fraction.'
references:
- doi: 10.48550/arxiv.2603.10979
  arxiv: null
  title: Learning Adaptive Force Control for Contact-Rich Sample Scraping with Heterogeneous
    Materials
  year: 2026
  resolved: true
- doi: 10.1109/case59546.2024.10711291
  arxiv: '2209.14875'
  title: Accelerating Laboratory Automation Through Robot Skill Learning For Sample
    Scraping
  year: 2024
  resolved: true
tags:
- scrape
- conform
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'OVERLAP: this is the hard-edge-on-soft-body split already in tip_nail_scoop,
  and the compliant core already in pad_core; I add only the heterogeneous-deposit
  requirement and the force numbers, with no printed build. Explicitly flagged inference:
  the papers claim the adaptation in software (impedance control plus RL); reading
  it as a passive compliant lip is my translation, not their result - the 10.9% gain
  is a control result and will not be reproduced by geometry alone. NO FDM or any
  other print evidence in either source. print_scale_mm [15, 40] proposed as a lip
  cassette in the same tip mount as pad_* bricks; bio_scale_mm [5, 20] is the contact
  patch, device scale, no organism. Reported measured values: +10.9% mean over the
  fixed-wrench baseline, five material setups, Franka Research 3, Perlin-noise sphere
  field, heterogeneous granular/powdery and viscous materials; no newton values, no
  cleaning fraction.'
provenance:
  query: robotic sample scraping laboratory
  seed: k023
  source: openalex
  worker: k023
  batch: 4
---

# Compliant-backed scraper lip, patchwise dislodgement

Organism: none (scraper edge set into a compliant backing pad).

Structure. A stiff scraping edge held in an elastomer pad so the edge can tilt and sink locally, presenting a short line of contact that conforms to a cylindrical wall instead of bridging it.

Function. Clears a deposit whose hardness, cohesion and thickness vary from patch to patch in one pass, without shoving the thin-walled container out of its rack.

Mechanism. The robotic version models the sample as a cloud of spheres, each with its own dislodgement-force threshold generated procedurally with Perlin noise, and a high-level learner adjusts the commanded contact wrench patch by patch under a low-level Cartesian impedance controller. Compliance performs the same job in hardware: over a stubborn patch the backing deflects and local edge load rises, over a weak patch the edge floats, so one commanded preload spans a range of thresholds. Keeping the edge on a compliant mount also decouples peak load from container displacement, which is the failure mode both scraping papers penalise.

Scale: organism 5 to 20 mm; proposed brick 15 to 40 mm.

References:
- Learning Adaptive Force Control for Contact-Rich Sample Scraping with Heterogeneous Materials (2026), doi:10.48550/arxiv.2603.10979
- Accelerating Laboratory Automation Through Robot Skill Learning For Sample Scraping (2024), doi:10.1109/case59546.2024.10711291

Notes. OVERLAP: this is the hard-edge-on-soft-body split already in tip_nail_scoop, and the compliant core already in pad_core; I add only the heterogeneous-deposit requirement and the force numbers, with no printed build. Explicitly flagged inference: the papers claim the adaptation in software (impedance control plus RL); reading it as a passive compliant lip is my translation, not their result - the 10.9% gain is a control result and will not be reproduced by geometry alone. NO FDM or any other print evidence in either source. print_scale_mm [15, 40] proposed as a lip cassette in the same tip mount as pad_* bricks; bio_scale_mm [5, 20] is the contact patch, device scale, no organism. Reported measured values: +10.9% mean over the fixed-wrench baseline, five material setups, Franka Research 3, Perlin-noise sphere field, heterogeneous granular/powdery and viscous materials; no newton values, no cleaning fraction.
