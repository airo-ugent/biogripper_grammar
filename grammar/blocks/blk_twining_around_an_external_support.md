---
id: blk_twining_around_an_external_support
name: Twining around an external support
organism: Twining vines and climbing stems around a host axis
structure: Two independent soft growing bodies running alongside one stiffer central
  tube, gripping it with compliant mounting tips so the tube is never embedded inside
  either body and stays exposed along its length.
function: Carries an instrument, cable or cleaning medium to the front of the reach
  while keeping it open to the environment along the whole path, so a brush, squeegee
  edge or suction tube works from the side and not only from the tip.
mechanism: Each vine grows and steers on its own; because their mounting tips share
  the channel, differential actuation of the two vines yaws and pitches the assembly
  while the channel advances unsupported inside their grip. Wrapping an external channel
  avoids the friction, the tool-diameter ceiling and the tip-only access that an integrated
  channel costs, and independent actuation also gives active steering during growth.
bio_scale_mm:
- 10.0
- 60.0
print_scale_mm:
- 15.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- pneumatic
- tendon
- passive
parameters:
- name: carrier channel outer diameter
  min: 6
  max: 12
  unit: mm
  note: 'my proposal: a brush shaft, suction tube or wiper rod a printed cradle can
    hold'
- name: mount spacing
  min: 20
  max: 60
  unit: mm
  note: matched to the pouch pitch used on vine bodies; sources give no spacing
- name: steering angle achieved
  min: 0
  max: 90
  unit: deg
  note: nearly 90 deg during growth with two coupled vines
- name: number of carrier bodies
  min: 2
  max: 3
  unit: count
  note: two demonstrated; three actuator lines give full 3D steering on a single body
- name: grip compliance
  min: null
  max: null
  unit: null
  note: soft mounting tips; durometer or stiffness not reported
references:
- doi: null
  arxiv: '2609.03758'
  title: A Multi-Vine Soft Robot Enabling Accessible Working Channel and Steering
  year: 2026
  resolved: true
- doi: 10.1109/robosoft51838.2021.9479192
  arxiv: '2203.15145'
  title: 'RoBoa: Construction and Evaluation of a Steerable Vine Robot for Search
    and Rescue Applications'
  year: 2022
  resolved: true
- doi: null
  arxiv: '2607.20392'
  title: Distributed Acoustic Localization Array Deployed Using a Soft Everting Vine
    Robot
  year: 2026
  resolved: true
tags:
- reach
- wrap
- clean
- capture
confidence: 0.7
status: verified
restricted: false
notes: 'Overlap: dg2f_tip, rm49, iso50 and finger_root all fix an interface at the
  end of a brick; this adds an intermediate compliant cradle that carries a rod or
  tube along the finger, plus the payload-on-the-outside idea corroborated by RoBoa
  (sensor head mounted outside at the tip) and by the acoustic array mounted on the
  outer wall so sensors evert into place along the body. Highest-confidence brick
  of this seed because the cradle itself is a plain printed compliant part (passive),
  and it can be paired with any actuator, including a tendon or the host jaw. Doubt:
  the source is an abstract-only hit (no text file), so wall thickness, tip geometry
  and channel fixation are unresolved; bio_scale_mm is a bracket proposed from the
  companion vine-robot body sizes, not a measured plant or robot dimension.'
provenance:
  query: everting vine robot
  seed: s135
  source: arxiv
  worker: s135
  batch: 1
---

# Twining around an external support

Organism: Twining vines and climbing stems around a host axis.

Structure. Two independent soft growing bodies running alongside one stiffer central tube, gripping it with compliant mounting tips so the tube is never embedded inside either body and stays exposed along its length.

Function. Carries an instrument, cable or cleaning medium to the front of the reach while keeping it open to the environment along the whole path, so a brush, squeegee edge or suction tube works from the side and not only from the tip.

Mechanism. Each vine grows and steers on its own; because their mounting tips share the channel, differential actuation of the two vines yaws and pitches the assembly while the channel advances unsupported inside their grip. Wrapping an external channel avoids the friction, the tool-diameter ceiling and the tip-only access that an integrated channel costs, and independent actuation also gives active steering during growth.

Scale: organism 10 to 60 mm; proposed brick 15 to 80 mm.

References:
- A Multi-Vine Soft Robot Enabling Accessible Working Channel and Steering (2026), arXiv:2609.03758
- RoBoa: Construction and Evaluation of a Steerable Vine Robot for Search and Rescue Applications (2022), doi:10.1109/robosoft51838.2021.9479192
- Distributed Acoustic Localization Array Deployed Using a Soft Everting Vine Robot (2026), arXiv:2607.20392

Notes. Overlap: dg2f_tip, rm49, iso50 and finger_root all fix an interface at the end of a brick; this adds an intermediate compliant cradle that carries a rod or tube along the finger, plus the payload-on-the-outside idea corroborated by RoBoa (sensor head mounted outside at the tip) and by the acoustic array mounted on the outer wall so sensors evert into place along the body. Highest-confidence brick of this seed because the cradle itself is a plain printed compliant part (passive), and it can be paired with any actuator, including a tendon or the host jaw. Doubt: the source is an abstract-only hit (no text file), so wall thickness, tip geometry and channel fixation are unresolved; bio_scale_mm is a bracket proposed from the companion vine-robot body sizes, not a measured plant or robot dimension.
