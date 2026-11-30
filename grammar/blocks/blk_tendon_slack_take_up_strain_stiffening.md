---
id: blk_tendon_slack_take_up_strain_stiffening
name: Tendon slack take-up strain stiffening
organism: Mammalian digital flexor tendon (human finger extrinsic tendons; positional
  versus energy-storing tendon types)
structure: 'A tendon is a hierarchical bundle of collagen fascicles whose structure
  is graded to the stresses it carries, from molecular to gross level, and the finger''s
  extrinsic tendon works in series with a muscle belly whose own activation changes
  its stiffness. At organ level the path includes slack: van Beek 2019 imaged FDS
  tendons just proximal to the wrist crease and saw that the tendon first travels
  through a range with little or no displacement before moving in step with the finger.'
function: It makes one element soft under small load and hard under large load without
  any separate actuator, protecting the muscle from shock at low force and transmitting
  near-full force once recruited. Benjamin 2008 treats this grading as the essence
  of tendon structure-function, with positional tendons stiff and energy-storing tendons
  compliant.
mechanism: 'Small loads are spent straightening the wavy fibre bundle and taking up
  slack in the series-elastic path, so tangent stiffness is low; once recruitment
  is complete the load-bearing fibres themselves stretch and stiffness rises steeply
  - a one-way stiffness switch driven by the load. Xu 2024 reproduced the effect deliberately
  in a tendon-driven arm, adding an adjustable tensioning mechanism to eliminate cable
  relaxation and a tension-amplification tendon to raise overall stiffness and output
  torque. For a brick: a printed serpentine or looped tendon line inside a TPU finger,
  with a screw or wedge tensioner, is compliant while the wave or loop opens and nearly
  inextensible once it is straight, so pre-tension alone selects the stiffness state.'
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 10.0
- 60.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- passive
- servo
parameters:
- name: slack / take-up travel before the line loads
  min: 1
  max: 15
  unit: mm
  note: print suggestion, not a source value; anchored on the same 0-15 mm of anchor
    travel Sornkarn 2016 used to dial stiffness, and on van Beek 2019's observed no-displacement
    onset period
- name: crimp amplitude of the embedded line (wave height)
  min: 0.5
  max: 4
  unit: mm
  note: my print suggestion; must exceed two or three nozzle widths to be printable
    as an undulating channel or a pre-slackened filament
- name: crimp wavelength of the embedded line
  min: 3
  max: 20
  unit: mm
  note: my print suggestion; sets how much of the travel is spent in the low-stiffness
    toe
- name: toe-region strain fraction of total line length
  min: 2
  max: 15
  unit: '% strain'
  note: print suggestion; Benjamin 2008 (abstract only here) supports graded structure
    but the numeric toe-region strain is not in the text I read
- name: tensioner adjustment travel
  min: 5
  max: 25
  unit: mm
  note: print suggestion for a turnbuckle/block, sized so it fits a 10-20 mm brick;
    Xu 2024 states an adjustable-tension mechanism but gives no dimension in the abstract
- name: moment-arm radius of the tensioned line
  min: 6.8
  max: 6.8
  unit: mm
  note: Sornkarn 2016; joint stiffness is proportional to this radius, so it multiplies
    whatever the taken-up line delivers
references:
- doi: 10.1111/j.1469-7580.2008.00864.x
  arxiv: null
  title: 'Structure-function relationships in tendons: a review'
  year: 2008
  resolved: true
- doi: 10.1007/s00221-019-05487-1
  arxiv: null
  title: 'Single finger movements in the aging hand: changes in finger independence,
    muscle activation patterns and tendon displacement in older adults'
  year: 2019
  resolved: true
- doi: 10.48550/arxiv.2405.04821
  arxiv: null
  title: 'ATDM: An Anthropomorphic Aerial Tendon-driven Manipulator with Low-Inertia
    and High-Stiffness'
  year: 2024
  resolved: true
tags:
- stiffen
- grasp
confidence: 0.7
status: verified
restricted: false
notes: 'Distinct from the co-contraction card: the switch here is one-way and passive
  (load itself removes the slack), so it needs no second tendon and no second servo.
  Overlap: complements ''route'' and ''spool'' (this is a slack/pretension feature
  of a routing line, not a new body) and is NOT the same as ''jamming_string'', which
  stiffens by inter-particle locking under vacuum; the two could be stacked in one
  segment. Honesty flags: Benjamin 2008 was read at abstract level only (no full text
  in this batch), so the micro-crimp story rests on standard tendon biology plus van
  Beek 2019''s organ-level slack observation, and I put no print evidence in either
  list because no source in this hit set states a printing process for this mechanism
  (Xu 2024 reports lattice/topology-optimised links and a prototype but never says
  FDM or another process in the abstract, and states no dimensions - so it also sets
  no scale here). bio_scale_mm 10-60 mm is a proxy for the finger-level slack-take-up
  span (extrinsic FDS tendon from just proximal to the wrist crease to its PIP insertion
  is longer, but the recruiting unit at one joint is roughly a segment); print_scale_mm
  equals it so the tensioner block (10-20 mm) and the slackened line (up to 60 mm)
  both fit the 5-150 mm brick rule and the 60-180 mm finger budget.'
provenance:
  query: antagonistic tendon co-contraction stiffness finger
  seed: s035
  source: openalex
  worker: s035
  batch: 1
---

# Tendon slack take-up strain stiffening

Organism: Mammalian digital flexor tendon (human finger extrinsic tendons; positional versus energy-storing tendon types).

Structure. A tendon is a hierarchical bundle of collagen fascicles whose structure is graded to the stresses it carries, from molecular to gross level, and the finger's extrinsic tendon works in series with a muscle belly whose own activation changes its stiffness. At organ level the path includes slack: van Beek 2019 imaged FDS tendons just proximal to the wrist crease and saw that the tendon first travels through a range with little or no displacement before moving in step with the finger.

Function. It makes one element soft under small load and hard under large load without any separate actuator, protecting the muscle from shock at low force and transmitting near-full force once recruited. Benjamin 2008 treats this grading as the essence of tendon structure-function, with positional tendons stiff and energy-storing tendons compliant.

Mechanism. Small loads are spent straightening the wavy fibre bundle and taking up slack in the series-elastic path, so tangent stiffness is low; once recruitment is complete the load-bearing fibres themselves stretch and stiffness rises steeply - a one-way stiffness switch driven by the load. Xu 2024 reproduced the effect deliberately in a tendon-driven arm, adding an adjustable tensioning mechanism to eliminate cable relaxation and a tension-amplification tendon to raise overall stiffness and output torque. For a brick: a printed serpentine or looped tendon line inside a TPU finger, with a screw or wedge tensioner, is compliant while the wave or loop opens and nearly inextensible once it is straight, so pre-tension alone selects the stiffness state.

Scale: organism 10 to 60 mm; proposed brick 10 to 60 mm.

References:
- Structure-function relationships in tendons: a review (2008), doi:10.1111/j.1469-7580.2008.00864.x
- Single finger movements in the aging hand: changes in finger independence, muscle activation patterns and tendon displacement in older adults (2019), doi:10.1007/s00221-019-05487-1
- ATDM: An Anthropomorphic Aerial Tendon-driven Manipulator with Low-Inertia and High-Stiffness (2024), doi:10.48550/arxiv.2405.04821

Notes. Distinct from the co-contraction card: the switch here is one-way and passive (load itself removes the slack), so it needs no second tendon and no second servo. Overlap: complements 'route' and 'spool' (this is a slack/pretension feature of a routing line, not a new body) and is NOT the same as 'jamming_string', which stiffens by inter-particle locking under vacuum; the two could be stacked in one segment. Honesty flags: Benjamin 2008 was read at abstract level only (no full text in this batch), so the micro-crimp story rests on standard tendon biology plus van Beek 2019's organ-level slack observation, and I put no print evidence in either list because no source in this hit set states a printing process for this mechanism (Xu 2024 reports lattice/topology-optimised links and a prototype but never says FDM or another process in the abstract, and states no dimensions - so it also sets no scale here). bio_scale_mm 10-60 mm is a proxy for the finger-level slack-take-up span (extrinsic FDS tendon from just proximal to the wrist crease to its PIP insertion is longer, but the recruiting unit at one joint is roughly a segment); print_scale_mm equals it so the tensioner block (10-20 mm) and the slackened line (up to 60 mm) both fit the 5-150 mm brick rule and the 60-180 mm finger budget.
