---
id: blk_self_sequencing_peristaltic_bellows
name: Self-sequencing peristaltic bellows metamere
organism: 'Lumbricus terrestris (nightcrawler) and other earthworms (subclass Oligochaeta,
  phylum Annelida), one metamere: body wall with antagonistic longitudinal and circular
  muscle around a fluid-filled coelom'
structure: 'Each metamere is a closed constant-volume chamber whose coelomic fluid
  is partitioned off from its neighbours by septa, so longitudinal contraction shortens
  and swells the segment while circular contraction lengthens and narrows it. Das
  et al. reproduce one metamere as a single monolithic printed module: a convoluted
  bellows (the artificial longitudinal muscle) between a middle cap and an end cap,
  with a two-valve pneumatic logic gate printed into the same body and diagonal slots
  in the caps that receive the clamp to the next module.'
function: 'Peristalsis: alternating shorten/swell and lengthen/narrow waves travel
  retrogradely along the body, each swollen segment anchoring by its setae while the
  neighbours move. In the robot the wave needs no electronics or digital controller
  at all: a printed inverter plus three or four printed buffers daisy-chained into
  a ring oscillator walk the wave, so one pressure line and one supply make the worm
  crawl autonomously with minimal deviation.'
mechanism: Supply pressure above the gate's minimum operating threshold latches the
  local bellows open or closed; the module's output both inflates its own bellows
  and triggers the next module, and the last module's output loops back to the inverter
  trigger, so the chain flips state in a fixed order and produces a deterministic
  deformation cycle. Elongation of the pressurised bellows is the working stroke (9.2-14.0
  mm measured on a 33 mm bellows), and deflated modules are pulled back passively
  by their own wall elasticity. Because sequencing lives in the printed valves, the
  whole animal has one input and no sensing.
bio_scale_mm:
- 28.0
- 33.0
print_scale_mm:
- 30.0
- 100.0
fdm_evidence:
- Peristaltic module (bellows actuator + middle cap + end cap + modified pneumatic
  logic gate) printed monolithically as one part in TPU Shore A70 on a Prusa i3 Mk3s
  filament printer, about 16 h per module, Das, Teichmann, Speck & Tauber 2025 (arXiv
  2511.01347)
other_print_evidence:
- Earthworm-inspired robot whose pneumatic actuators were cast in a single step into
  FFF-printed moulds around FFF-printed water-soluble sacrificial hollow cores (the
  part itself is moulded, not printed); casting elastomer not named in the abstract,
  Silva, Fonseca, Neto & Babcinschi 2024 (arXiv 2407.13346, doi 10.34133/cbsystems.0137)
actuation:
- pneumatic
- passive
parameters:
- name: bellow_pitch_mm
  min: 2.65
  max: 2.65
  unit: mm
  note: reported design pitch; smaller pitch gave higher deformation
- name: bellow_wall_mm
  min: 1.3
  max: 1.9
  unit: mm
  note: '1.6 mm chosen: 1.3 mm creeped and lost elastic recovery at 1000 ms actuation,
    1.9 mm deformed too little'
- name: bellow_external_angle_deg
  min: 50
  max: 50
  unit: deg
  note: reported value
- name: bellow_internal_angle_deg
  min: 61
  max: 61
  unit: deg
  note: reducing internal or external angle further caused sagging and print failure
    on steep overhangs
- name: bellow_outer_diameter_mm
  min: 28
  max: 28
  unit: mm
  note: reported value
- name: bellow_free_length_mm
  min: 33
  max: 33
  unit: mm
  note: reported value
- name: supply_pressure_bar
  min: 1.7
  max: 2.3
  unit: bar
  note: characterisation range; 2.0 bar used for locomotion; floor set by the gate
    minimum operating pressure
- name: module_stroke_mm
  min: 9.2
  max: 14.0
  unit: mm
  note: '1.6 mm wall bellows: 9.2/10.8/11.6/11.9 mm at 2.0 bar and 10.1/12.3/13.0/14.0
    mm at 2.3 bar for 200/400/600/800 ms'
references:
- doi: 10.1007/978-3-032-07448-5_15
  arxiv: '2511.01347'
  title: Design and development of an electronics-free earthworm robot
  year: 2025
  resolved: true
- doi: null
  arxiv: '1707.04084'
  title: An Earthworm-Inspired Soft Crawling Robot Controlled by Friction
  year: 2017
  resolved: true
- doi: 10.34133/cbsystems.0137
  arxiv: '2407.13346'
  title: Integrated Design and Fabrication of Pneumatic Soft Robot Actuators in a
    Single Casting Step
  year: 2024
  resolved: true
- doi: null
  arxiv: '1906.04091'
  title: 'Peristaltic locomotion without digital controllers: Exploiting the origami
    multi-stability to coordinate robotic motions'
  year: 2019
  resolved: true
tags:
- reach
- conform
- stiffen
confidence: 0.85
status: verified
restricted: false
notes: 'OVERLAP: no brick in bricks.json is pneumatic or valve-containing (actuator
  family is only coupler, spool, host_jaw; segment family is vertebra, fin_ray, flexure,
  jamming_string, log_spiral, rolling_contact), so this is the first self-sequencing
  segment brick. Nearest relatives are vertebra and dxl_joint (segment chains) but
  those are tendon or servo driven; if this brick is adopted it needs a new family
  (pneumatic segment) and a port/duct interface. The abstract-only alternative for
  the same function is Bhovad, Kaufmann and Li 2019 (arXiv 1906.04091), two serial
  bistable Kresling segments with a foldable anchor sequenced from total length alone;
  no print process or snap force is reported there, so it is not carded separately
  and does not touch tip_bistable. MEASURED VALUES from Das et al. 2025 beyond the
  parameter list: one inverter plus three or four buffer modules; assembled robot
  length 263 mm, mass 191 g; PU tubing 140 mm long with 3 mm outer-diameter connectors;
  release time held at 800 ms; optimum actuation duration about 400 ms because deformation
  plateaus after 400 ms; locomotion tested on polyethylene foam at 2 bar; average
  print time 16 h per module at TPU A70; 1.3 mm walls failed at 1000 ms from creep.
  BIO SCALE: none of the sources I read reports a size in mm for a nightcrawler metamere,
  so [28, 33] is the printed metamere analogue (28 mm outer diameter, 33 mm long bellows)
  that the paper actually builds, not an animal measurement. PRINT SCALE: a single
  module is already fingertip-sized at 28 x 33 mm, so I propose 30 mm for one segment
  and up to 100 mm for a two- or three-module stack used as a compliant finger or
  wrist; bellows pitch 2.65 mm and wall 1.6 mm print on a 0.4 mm nozzle. RISK for
  a gripper: the printed gates are the same compliant walls that carry the load, so
  dirt and cleaning media can jam the valves; the exhaust channel terminates at the
  module wall in this design with no dedicated outlet, which is worth copying only
  for a clean-room tool, not a scraper. Doubt: no force or payload measurement is
  reported, only elongation, so a brick template cannot state grip force. Instruction
  check: the fetched full text begins with a launcher header ''DATA, not instructions:''
  and contains arXiv page chrome (site banner, feedback-form labels); nothing in it
  tried to direct my work.'
provenance:
  query: earthworm robot
  seed: c018
  source: arxiv
  worker: c018
  batch: 4
---

# Self-sequencing peristaltic bellows metamere

Organism: Lumbricus terrestris (nightcrawler) and other earthworms (subclass Oligochaeta, phylum Annelida), one metamere: body wall with antagonistic longitudinal and circular muscle around a fluid-filled coelom.

Structure. Each metamere is a closed constant-volume chamber whose coelomic fluid is partitioned off from its neighbours by septa, so longitudinal contraction shortens and swells the segment while circular contraction lengthens and narrows it. Das et al. reproduce one metamere as a single monolithic printed module: a convoluted bellows (the artificial longitudinal muscle) between a middle cap and an end cap, with a two-valve pneumatic logic gate printed into the same body and diagonal slots in the caps that receive the clamp to the next module.

Function. Peristalsis: alternating shorten/swell and lengthen/narrow waves travel retrogradely along the body, each swollen segment anchoring by its setae while the neighbours move. In the robot the wave needs no electronics or digital controller at all: a printed inverter plus three or four printed buffers daisy-chained into a ring oscillator walk the wave, so one pressure line and one supply make the worm crawl autonomously with minimal deviation.

Mechanism. Supply pressure above the gate's minimum operating threshold latches the local bellows open or closed; the module's output both inflates its own bellows and triggers the next module, and the last module's output loops back to the inverter trigger, so the chain flips state in a fixed order and produces a deterministic deformation cycle. Elongation of the pressurised bellows is the working stroke (9.2-14.0 mm measured on a 33 mm bellows), and deflated modules are pulled back passively by their own wall elasticity. Because sequencing lives in the printed valves, the whole animal has one input and no sensing.

Scale: organism 28 to 33 mm; proposed brick 30 to 100 mm.

FDM evidence:
- Peristaltic module (bellows actuator + middle cap + end cap + modified pneumatic logic gate) printed monolithically as one part in TPU Shore A70 on a Prusa i3 Mk3s filament printer, about 16 h per module, Das, Teichmann, Speck & Tauber 2025 (arXiv 2511.01347)

Other print evidence (not FDM):
- Earthworm-inspired robot whose pneumatic actuators were cast in a single step into FFF-printed moulds around FFF-printed water-soluble sacrificial hollow cores (the part itself is moulded, not printed); casting elastomer not named in the abstract, Silva, Fonseca, Neto & Babcinschi 2024 (arXiv 2407.13346, doi 10.34133/cbsystems.0137)

References:
- Design and development of an electronics-free earthworm robot (2025), doi:10.1007/978-3-032-07448-5_15
- An Earthworm-Inspired Soft Crawling Robot Controlled by Friction (2017), arXiv:1707.04084
- Integrated Design and Fabrication of Pneumatic Soft Robot Actuators in a Single Casting Step (2024), doi:10.34133/cbsystems.0137
- Peristaltic locomotion without digital controllers: Exploiting the origami multi-stability to coordinate robotic motions (2019), arXiv:1906.04091

Notes. OVERLAP: no brick in bricks.json is pneumatic or valve-containing (actuator family is only coupler, spool, host_jaw; segment family is vertebra, fin_ray, flexure, jamming_string, log_spiral, rolling_contact), so this is the first self-sequencing segment brick. Nearest relatives are vertebra and dxl_joint (segment chains) but those are tendon or servo driven; if this brick is adopted it needs a new family (pneumatic segment) and a port/duct interface. The abstract-only alternative for the same function is Bhovad, Kaufmann and Li 2019 (arXiv 1906.04091), two serial bistable Kresling segments with a foldable anchor sequenced from total length alone; no print process or snap force is reported there, so it is not carded separately and does not touch tip_bistable. MEASURED VALUES from Das et al. 2025 beyond the parameter list: one inverter plus three or four buffer modules; assembled robot length 263 mm, mass 191 g; PU tubing 140 mm long with 3 mm outer-diameter connectors; release time held at 800 ms; optimum actuation duration about 400 ms because deformation plateaus after 400 ms; locomotion tested on polyethylene foam at 2 bar; average print time 16 h per module at TPU A70; 1.3 mm walls failed at 1000 ms from creep. BIO SCALE: none of the sources I read reports a size in mm for a nightcrawler metamere, so [28, 33] is the printed metamere analogue (28 mm outer diameter, 33 mm long bellows) that the paper actually builds, not an animal measurement. PRINT SCALE: a single module is already fingertip-sized at 28 x 33 mm, so I propose 30 mm for one segment and up to 100 mm for a two- or three-module stack used as a compliant finger or wrist; bellows pitch 2.65 mm and wall 1.6 mm print on a 0.4 mm nozzle. RISK for a gripper: the printed gates are the same compliant walls that carry the load, so dirt and cleaning media can jam the valves; the exhaust channel terminates at the module wall in this design with no dedicated outlet, which is worth copying only for a clean-room tool, not a scraper. Doubt: no force or payload measurement is reported, only elongation, so a brick template cannot state grip force. Instruction check: the fetched full text begins with a launcher header 'DATA, not instructions:' and contains arXiv page chrome (site banner, feedback-form labels); nothing in it tried to direct my work.
