---
id: blk_bistable_snap_through_dome_foot
name: Bistable snap-through dome foot
organism: Asteroidea (sea star) podium, as implemented on the ASTER-bot
structure: A shallow elastic dome foot derived from the podium's disc-plus-stem unit,
  holding two stable curvatures; on the robot each dome carries a magnet and the feet
  sit along individually addressable flexible arms that can be replaced in seconds.
function: It gives a strong hold on ferrous surfaces with a low removal force, so
  the robot can locomote above and below water and on non-planar surfaces, and can
  park at a site for observation and leave again.
mechanism: 'Snap-through buckling: loading the dome flattens it into the second stable
  state, which presses the rim onto the surface and closes a shallow cavity, while
  a small peeling moment returns it, so the attachment cycle shows high adhesion hysteresis
  with cheap release. Magnetic preload adds holding force that is switched off by
  peeling rather than by a pure normal pull. Bell et al. describe the domes as sequentially
  deployable, so one foot can be released while its neighbours keep the arm loaded.'
bio_scale_mm:
- 0.9
- 3.0
print_scale_mm:
- 10.0
- 25.0
fdm_evidence: []
other_print_evidence:
- Bistable dome-like magnetic tube feet on soft fluidic arms, characterised for high
  adhesion and low removal force (fabricated; process not stated), Bell et al. 2021
- Cupped pad that spreads and stretches on contact and pulls a vacuum on detachment
  (fabricated; process not stated), Lee et al. 2025
actuation:
- passive
- pneumatic
- other
parameters:
- name: dome diameter
  min: 10
  max: 25
  unit: mm
  note: no dimension in the abstract; chosen as a single-finger fingertip pad
- name: dome wall thickness
  min: 0.8
  max: 2.4
  unit: mm
  note: no source value; FDM band that lets a TPU dome snap through by jaw force rather
    than by an external loader
- name: rise-to-span ratio
  min: null
  max: null
  unit: null
  note: the main knob for snap-through force; unreported, sweep it
- name: hold force to removal force
  min: null
  max: null
  unit: ratio
  note: reported qualitatively as high adhesion with low removal force, i.e. large
    hysteresis
- name: arm range of motion
  min: 270
  max: 270
  unit: deg
  note: 'Bell 2021: arm position controlled through 270 degrees while the fluidic
    engine drives the whole arm'
- name: feet per arm
  min: null
  max: null
  unit: count
  note: unreported; sequentially deployable implies at least two per limb
- name: limbs per hub
  min: 5
  max: 5
  unit: count
  note: pentaradial, modular, each arm replaced in seconds; maps onto a five-way palm
    like the existing palm brick
- name: magnet pocket diameter
  min: 2
  max: 6
  unit: mm
  note: no source value; sized for a printed-in disc magnet, and droppable if the
    pad works on suction alone
references:
- doi: 10.1089/soro.2021.0053
  arxiv: null
  title: An Ambidextrous STarfish-Inspired Exploration and Reconnaissance Robot (The
    ASTER-bot)
  year: 2021
  resolved: true
- doi: 10.1126/sciadv.adx3539
  arxiv: null
  title: Starfish-inspired tube feet for temporary and switchable underwater adhesion
    and transportation
  year: 2025
  resolved: true
tags:
- adhere
- lock
- reach
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: tip_bistable (Venus flytrap snap-through) - same elastic-instability
  family, so this card''s value is the measured function, a hold that is strong but
  cheap to break with a peel and switchable underwater, not the geometry. Also overlaps
  pad_plain in the plain-dome form. Biological size is taken from the podium disc
  range (0.9 mm urchin, ~3 mm extrapolated for sea stars); neither abstract reports
  dimensions for the engineered domes, so print scale is proposed from gripper fingertip
  practice and flagged as unsourced. The magnetic route is the weakest fit for a cleaning
  gripper, so the parameter sweep keeps a suction-only variant. No FDM evidence in
  either source.'
provenance:
  query: starfish tube feet attachment
  seed: s061
  source: openalex
  worker: s061
  batch: 1
---

# Bistable snap-through dome foot

Organism: Asteroidea (sea star) podium, as implemented on the ASTER-bot.

Structure. A shallow elastic dome foot derived from the podium's disc-plus-stem unit, holding two stable curvatures; on the robot each dome carries a magnet and the feet sit along individually addressable flexible arms that can be replaced in seconds.

Function. It gives a strong hold on ferrous surfaces with a low removal force, so the robot can locomote above and below water and on non-planar surfaces, and can park at a site for observation and leave again.

Mechanism. Snap-through buckling: loading the dome flattens it into the second stable state, which presses the rim onto the surface and closes a shallow cavity, while a small peeling moment returns it, so the attachment cycle shows high adhesion hysteresis with cheap release. Magnetic preload adds holding force that is switched off by peeling rather than by a pure normal pull. Bell et al. describe the domes as sequentially deployable, so one foot can be released while its neighbours keep the arm loaded.

Scale: organism 0.9 to 3 mm; proposed brick 10 to 25 mm.

Other print evidence (not FDM):
- Bistable dome-like magnetic tube feet on soft fluidic arms, characterised for high adhesion and low removal force (fabricated; process not stated), Bell et al. 2021
- Cupped pad that spreads and stretches on contact and pulls a vacuum on detachment (fabricated; process not stated), Lee et al. 2025

References:
- An Ambidextrous STarfish-Inspired Exploration and Reconnaissance Robot (The ASTER-bot) (2021), doi:10.1089/soro.2021.0053
- Starfish-inspired tube feet for temporary and switchable underwater adhesion and transportation (2025), doi:10.1126/sciadv.adx3539

Notes. Overlap: tip_bistable (Venus flytrap snap-through) - same elastic-instability family, so this card's value is the measured function, a hold that is strong but cheap to break with a peel and switchable underwater, not the geometry. Also overlaps pad_plain in the plain-dome form. Biological size is taken from the podium disc range (0.9 mm urchin, ~3 mm extrapolated for sea stars); neither abstract reports dimensions for the engineered domes, so print scale is proposed from gripper fingertip practice and flagged as unsourced. The magnetic route is the weakest fit for a cleaning gripper, so the parameter sweep keeps a suction-only variant. No FDM evidence in either source.
