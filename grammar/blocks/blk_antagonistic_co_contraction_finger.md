---
id: blk_antagonistic_co_contraction_finger
name: Antagonistic co-contraction finger stiffening
organism: Homo sapiens (human finger flexor/extensor pairs; same strategy in monkey
  precision grip and elderly piano playing)
structure: Long extrinsic flexor (FDS/FDP) and extensor (ED) tendons cross the MCP,
  PIP and DIP joints on opposite sides of the joint axis, each finger served by its
  own band inside a shared muscle belly, with short intrinsic muscles adding a second
  pair at the MCP. Flexor and extensor can be activated together so the joint is loaded
  from both sides at once.
function: Simultaneous antagonist contraction tightens the joint, i.e. raises its
  mechanical impedance, letting the fingertip make accurate, stable force ramps and
  hold posture against perturbation - what people do when palpating soft tissue or
  pressing keys. Selective rather than uniform co-activation also sets the magnitude,
  shape and orientation of the endpoint stiffness ellipse at a lower energetic cost.
mechanism: Joint stiffness scales with the sum of the two antagonist tensions while
  net torque is their difference, so equal flexor and extensor pull cancels motion
  and multiplies stiffness; the same pre-load takes up slack in the series-elastic
  tendons, removing the initial no-displacement segment of the tendon-travel/finger-angle
  curve. Sornkarn 2016 emulated it with two identical 0.24 N/mm springs stretched
  from one movable anchor ring, giving Ks = 2*ra*R*ks*cos(theta) with R = 6.8 mm and
  ra swept over 0-15 mm, so stiffness is set independently of the rest angle. Bluiminck
  2023 got the same decoupling in an underactuated tendon gripper, where grasp force
  and joint stiffness were regulated independently for fragile objects.
bio_scale_mm:
- 70.0
- 150.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence:
- Antagonistic (agonist-antagonist) DEA-pair soft finger prosthesis, PLA printed on
  an FDM machine, Silva et al. 2024
other_print_evidence:
- Two-link variable-stiffness indentation probe with an antagonistic linear-spring
  pair and movable anchor ring, links stated only as ABS plastic (process unstated),
  Sornkarn et al. 2016
actuation:
- tendon
- servo
- other
parameters:
- name: antagonist pre-travel ra (anchor-ring / turnbuckle displacement)
  min: 0
  max: 15
  unit: mm
  note: Sornkarn 2016 simulation range; extends both springs equally, so it is the
    stiffness command decoupled from joint angle
- name: linear stiffness of each antagonist element
  min: 0.24
  max: 0.24
  unit: N/mm
  note: single commercial spring (ENTEX No.3552) used by Sornkarn 2016; only value
    reported - a printed TPU antagonist wall would be scaled around it
- name: moment-arm radius R where the antagonist line leaves the joint
  min: 6.8
  max: 6.8
  unit: mm
  note: Sornkarn 2016; joint stiffness is proportional to R, so a printed pulley radius
    is a direct stiffness dial
- name: joint deflection range over which stiffness holds
  min: -90
  max: 90
  unit: deg
  note: range simulated in Sornkarn 2016; cos(theta) term makes the switch angle-dependent
- name: finger link length (antagonist pair span)
  min: 70
  max: 80
  unit: mm
  note: base and tip links of Sornkarn 2016's finger-scale probe
- name: slack take-up before the tendon displaces
  min: null
  max: null
  unit: deg of finger flexion
  note: van Beek 2019 measured a distinct initial period with little to no FDS tendon
    displacement, longer/softer in older adults; magnitude not given in the text available
- name: co-contraction level (flexor:extensor drive ratio)
  min: null
  max: null
  unit: ratio of each muscle's maximum activation
  note: 'Ashkenazi 2025 review: selective, non-uniform co-activation shapes endpoint
    impedance cheaper than uniform stiffening; no numeric protocol in the text available'
references:
- doi: 10.1371/journal.pone.0156982
  arxiv: null
  title: Morphological Computation of Haptic Perception of a Controllable Stiffness
    Probe
  year: 2016
  resolved: true
- doi: 10.3389/fpsyg.2025.1386273
  arxiv: null
  title: 'Antagonistic muscular co-contraction for skilled, healthy piano technique:
    a scoping review'
  year: 2025
  resolved: true
- doi: 10.1007/s00221-019-05487-1
  arxiv: null
  title: 'Single finger movements in the aging hand: changes in finger independence,
    muscle activation patterns and tendon displacement in older adults'
  year: 2019
  resolved: true
- doi: 10.1155/2009/270829
  arxiv: null
  title: Design of a 2-Finger Hand Exoskeleton for Finger Stiffness Measurements
  year: 2009
  resolved: true
- doi: 10.3390/biomimetics9020110
  arxiv: null
  title: Finger Prosthesis Driven by DEA Pairs as Agonist-Antagonist Artificial Muscles
  year: 2024
  resolved: true
- doi: 10.1109/case56687.2023.10260297
  arxiv: null
  title: An Underactuated Tendon-Driven Gripper with Variable Stiffness for Deformable
    Agri-Food Objects
  year: 2023
  resolved: true
- doi: 10.1016/j.exger.2026.113240
  arxiv: null
  title: 'Age-related declines in ballistic plantarflexion: Contributions of muscle
    activity, intermuscular coordination, and Achilles tendon stiffness'
  year: 2026
  resolved: true
- doi: 10.22215/etd/2011-09019
  arxiv: null
  title: EMG-based assessment of active muscle stiffness and co-contraction in muscles
    with primary and secondary actions at the wrist during piano playing
  year: 2011
  resolved: true
tags:
- stiffen
- grasp
confidence: 0.85
status: verified
restricted: false
notes: 'Core card of the seed. Overlap: this is the pairing/control law rather than
  new anatomy - it uses brick ''route'' (volar and dorsal tendon lines over the same
  joint), two ''spool'' actuator lines, and turns ''return_strip'' (currently a passive
  extensor-ligament antagonist) into an actively tensioned second side; a ''dxl_joint''-based
  finger could carry the pair on two servos. No existing promoted brick covers stiffness
  switching by co-contraction (the closest, ''jamming_string'', stiffens by particle
  locking, not by opposed pre-load, and ''bird_tendon_lock'' locks without a stiffness
  dial). bio_scale_mm is a proxy: no source states the size of the antagonist unit,
  so I used Sornkarn''s finger-emulating link lengths (70 and 80 mm, total 290 mm
  incl. the indentation link) and rounded the functional pair to a 70-150 mm finger
  span. print_scale_mm 45-90 mm chosen to fit one or two phalangeal segments of the
  grammar''s 60-180 mm finger budget (docs/plans/2026-10-03-biogripper-grammar-plan.md:1258),
  so the same stamp serves as a segment and as a two-segment test finger; Silva 2024''s
  FDM finger is at human-finger scale, which supports the choice. Doubt: Sornkarn''s
  stiffness law depends on cos(theta), so a printed version will lose the switch near
  +/-90 deg; the ABS probe''s fabrication process is unstated, so I did not put it
  in fdm_evidence. Trapezanidou 2026 and Andison 2011 are abstract-level support for
  co-activation versus tendon stiffness being separable variables, not printed evidence.'
provenance:
  query: antagonistic tendon co-contraction stiffness finger
  seed: s035
  source: openalex
  worker: s035
  batch: 1
---

# Antagonistic co-contraction finger stiffening

Organism: Homo sapiens (human finger flexor/extensor pairs; same strategy in monkey precision grip and elderly piano playing).

Structure. Long extrinsic flexor (FDS/FDP) and extensor (ED) tendons cross the MCP, PIP and DIP joints on opposite sides of the joint axis, each finger served by its own band inside a shared muscle belly, with short intrinsic muscles adding a second pair at the MCP. Flexor and extensor can be activated together so the joint is loaded from both sides at once.

Function. Simultaneous antagonist contraction tightens the joint, i.e. raises its mechanical impedance, letting the fingertip make accurate, stable force ramps and hold posture against perturbation - what people do when palpating soft tissue or pressing keys. Selective rather than uniform co-activation also sets the magnitude, shape and orientation of the endpoint stiffness ellipse at a lower energetic cost.

Mechanism. Joint stiffness scales with the sum of the two antagonist tensions while net torque is their difference, so equal flexor and extensor pull cancels motion and multiplies stiffness; the same pre-load takes up slack in the series-elastic tendons, removing the initial no-displacement segment of the tendon-travel/finger-angle curve. Sornkarn 2016 emulated it with two identical 0.24 N/mm springs stretched from one movable anchor ring, giving Ks = 2*ra*R*ks*cos(theta) with R = 6.8 mm and ra swept over 0-15 mm, so stiffness is set independently of the rest angle. Bluiminck 2023 got the same decoupling in an underactuated tendon gripper, where grasp force and joint stiffness were regulated independently for fragile objects.

Scale: organism 70 to 150 mm; proposed brick 45 to 90 mm.

FDM evidence:
- Antagonistic (agonist-antagonist) DEA-pair soft finger prosthesis, PLA printed on an FDM machine, Silva et al. 2024

Other print evidence (not FDM):
- Two-link variable-stiffness indentation probe with an antagonistic linear-spring pair and movable anchor ring, links stated only as ABS plastic (process unstated), Sornkarn et al. 2016

References:
- Morphological Computation of Haptic Perception of a Controllable Stiffness Probe (2016), doi:10.1371/journal.pone.0156982
- Antagonistic muscular co-contraction for skilled, healthy piano technique: a scoping review (2025), doi:10.3389/fpsyg.2025.1386273
- Single finger movements in the aging hand: changes in finger independence, muscle activation patterns and tendon displacement in older adults (2019), doi:10.1007/s00221-019-05487-1
- Design of a 2-Finger Hand Exoskeleton for Finger Stiffness Measurements (2009), doi:10.1155/2009/270829
- Finger Prosthesis Driven by DEA Pairs as Agonist-Antagonist Artificial Muscles (2024), doi:10.3390/biomimetics9020110
- An Underactuated Tendon-Driven Gripper with Variable Stiffness for Deformable Agri-Food Objects (2023), doi:10.1109/case56687.2023.10260297
- Age-related declines in ballistic plantarflexion: Contributions of muscle activity, intermuscular coordination, and Achilles tendon stiffness (2026), doi:10.1016/j.exger.2026.113240
- EMG-based assessment of active muscle stiffness and co-contraction in muscles with primary and secondary actions at the wrist during piano playing (2011), doi:10.22215/etd/2011-09019

Notes. Core card of the seed. Overlap: this is the pairing/control law rather than new anatomy - it uses brick 'route' (volar and dorsal tendon lines over the same joint), two 'spool' actuator lines, and turns 'return_strip' (currently a passive extensor-ligament antagonist) into an actively tensioned second side; a 'dxl_joint'-based finger could carry the pair on two servos. No existing promoted brick covers stiffness switching by co-contraction (the closest, 'jamming_string', stiffens by particle locking, not by opposed pre-load, and 'bird_tendon_lock' locks without a stiffness dial). bio_scale_mm is a proxy: no source states the size of the antagonist unit, so I used Sornkarn's finger-emulating link lengths (70 and 80 mm, total 290 mm incl. the indentation link) and rounded the functional pair to a 70-150 mm finger span. print_scale_mm 45-90 mm chosen to fit one or two phalangeal segments of the grammar's 60-180 mm finger budget (docs/plans/2026-10-03-biogripper-grammar-plan.md:1258), so the same stamp serves as a segment and as a two-segment test finger; Silva 2024's FDM finger is at human-finger scale, which supports the choice. Doubt: Sornkarn's stiffness law depends on cos(theta), so a printed version will lose the switch near +/-90 deg; the ABS probe's fabrication process is unstated, so I did not put it in fdm_evidence. Trapezanidou 2026 and Andison 2011 are abstract-level support for co-activation versus tendon stiffness being separable variables, not printed evidence.
