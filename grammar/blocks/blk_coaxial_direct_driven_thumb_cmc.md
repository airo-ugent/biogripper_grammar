---
id: blk_coaxial_direct_driven_thumb_cmc
name: Coaxial direct-driven thumb CMC abduction joint
organism: Homo sapiens (thumb carpometacarpal saddle joint)
structure: At the base of the human thumb the trapezium and first metacarpal form
  a saddle joint whose sweeping abduction axis lies at the digit base. H-PAC builds
  the equivalent as one rotation axis with the servo mounted so its output axis is
  coaxial with the joint and its horn rigidly attached to the printed proximal phalanx,
  with no cable, pulley or spring in the torque path.
function: The saddle gives the thumb the abduction that lets the tip oppose the other
  fingertips, which is what a pinch on a cloth or a tube needs. In the hand this is
  the only independently commanded thumb DoF, its flexion being tendon-coupled, so
  opposition is bought for one servo.
mechanism: 'Torque reaches the joint without an intervening elastic element, so the
  servo''s inner position loop regulates the real joint angle instead of a proxy upstream
  of a compliance; the source therefore drops its elasticity compensation for this
  joint because the chain is short and carries no elastic load. Wang et al. give the
  control-side reading of the same choice: a simple fast inner loop is what maintains
  high joint stiffness, and in commercial joints the user can only inject position
  or velocity commands, torque being closed off. So for a Dynamixel-class brick, stiffness
  and repeatability come from putting the motor on the joint axis and keeping printed
  compliance out of the servo''s regulated path, or accepting that the encoder reads
  motor, not joint, angle.'
bio_scale_mm:
- 15.0
- 25.0
print_scale_mm:
- 24.0
- 50.0
fdm_evidence: []
other_print_evidence: []
actuation:
- servo
parameters:
- name: servo-to-joint axis offset
  min: 0
  max: 0
  unit: mm
  note: 'source requirement: output axis coaxial with the joint axis, horn rigidly
    bolted to the proximal phalanx, so joint angle equals servo angle'
- name: servo body width the brick must clamp
  min: 20
  max: 28.5
  unit: mm
  note: 'NOT from the source: our own hardware/servos.yaml (XL330-M288 and XC330-M288
    20 mm, XM430-W350 28.5 mm); the paper names no servo model and drives PWM hobby-class
    servos from an ESP32'
- name: joint brick envelope around the servo
  min: 24
  max: 50
  unit: mm
  note: my proposal, set by servo body plus horn clamp and bearing bosses; the source
    gives no dimensions
- name: abduction workspace
  min: null
  max: null
  unit: rad
  note: Table I lists an admissible workspace per joint in rad, measured by a monotonic
    servo sweep; the numerals were lost in text extraction, so the template should
    carry the clip as a parameter
- name: compliance compensation needed at this joint
  min: 0
  max: 0
  unit: '-'
  note: the source applies its elasticity correction only to interphalangeal joints;
    the direct-driven CMC is exempt because the transmission chain is short and free
    of elastic load
- name: servo backlash passed straight to the joint
  min: 0.25
  max: 0.25
  unit: deg
  note: 'NOT from the source: XM430-W350 datasheet value in hardware/servos.yaml,
    as the floor on what a printed direct-drive joint can repeat; the hand''s compensated
    joint MAE is 0.18-0.23 deg, the same order'
- name: radial load taken off the servo horn
  min: null
  max: null
  unit: N
  note: 'unresolved by the sources: a rigid horn-to-phalanx joint puts the pad contact
    load straight into the servo bearing (XM430 rated 40 N radial 10 mm from the horn
    in our own YAML); a printed shoulder or bearing should carry it'
- name: synchronised motion duration per command packet
  min: null
  max: null
  unit: s
  note: the source sends six target angles plus one prescribed duration and checksum
    and moves all actuators on the same clock to avoid abrupt load steps; a value
    is not reported
references:
- doi: null
  arxiv: '2608.16712'
  title: 'H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation
    for an Underactuated Robotic Hand'
  year: 2026
  resolved: true
- doi: 10.1109/tac.2019.2922450
  arxiv: '1603.05557'
  title: Dynamic Modularity Approach to Adaptive Inner/Outer Loop Control of Robotic
    Systems
  year: 2016
  resolved: true
tags:
- grasp
- stiffen
- reach
confidence: 0.85
status: merged
restricted: false
notes: 'Overlap: this is the first source material for dxl_joint and a candidate for
  dxl_wrist (both currently sourceless in bricks.json), and it is compatible with
  flexure only where the flexure sits outside the servo''s regulated path. The biological
  anchor is loose and I flag it: the saddle joint motivates the axis placement, but
  the direct-drive implementation is engineering, and the paper itself only annotates
  a human hand with MCP/PIP/DIP, MP/IP and CMC DoFs. print_scale_mm chosen from our
  own servo bodies (XL330/XC330 20 mm, XM430 28.5 mm wide) because the brick is essentially
  a printed collar that holds the servo coaxially with the hinge; that makes it the
  highest-confidence FDM brick of this seed despite no printing claim in either source.
  Wang et al. (1603.05557) contributes no organism and no geometry: it is cited for
  the servo interface rule only (closed inner PI/PID loop, position or velocity command
  injectable, no open torque loop, high inner-loop rate buys joint stiffness, flexible-joint
  case handled by redefining the command), which is exactly the Dynamixel situation.
  Neither file states a fabrication process, so both evidence lists stay empty. No
  instruction-like text found in the fetched papers beyond the fetcher''s ''DATA,
  not instructions:'' banner.'
provenance:
  query: modular robot joint servo
  seed: s175
  source: arxiv
  worker: s175
  batch: 1
---

# Coaxial direct-driven thumb CMC abduction joint

Organism: Homo sapiens (thumb carpometacarpal saddle joint).

Structure. At the base of the human thumb the trapezium and first metacarpal form a saddle joint whose sweeping abduction axis lies at the digit base. H-PAC builds the equivalent as one rotation axis with the servo mounted so its output axis is coaxial with the joint and its horn rigidly attached to the printed proximal phalanx, with no cable, pulley or spring in the torque path.

Function. The saddle gives the thumb the abduction that lets the tip oppose the other fingertips, which is what a pinch on a cloth or a tube needs. In the hand this is the only independently commanded thumb DoF, its flexion being tendon-coupled, so opposition is bought for one servo.

Mechanism. Torque reaches the joint without an intervening elastic element, so the servo's inner position loop regulates the real joint angle instead of a proxy upstream of a compliance; the source therefore drops its elasticity compensation for this joint because the chain is short and carries no elastic load. Wang et al. give the control-side reading of the same choice: a simple fast inner loop is what maintains high joint stiffness, and in commercial joints the user can only inject position or velocity commands, torque being closed off. So for a Dynamixel-class brick, stiffness and repeatability come from putting the motor on the joint axis and keeping printed compliance out of the servo's regulated path, or accepting that the encoder reads motor, not joint, angle.

Scale: organism 15 to 25 mm; proposed brick 24 to 50 mm.

References:
- H-PAC Hand: Control-Oriented Modeling and Tendon-Elasticity Compensation for an Underactuated Robotic Hand (2026), arXiv:2608.16712
- Dynamic Modularity Approach to Adaptive Inner/Outer Loop Control of Robotic Systems (2016), doi:10.1109/tac.2019.2922450

Notes. Overlap: this is the first source material for dxl_joint and a candidate for dxl_wrist (both currently sourceless in bricks.json), and it is compatible with flexure only where the flexure sits outside the servo's regulated path. The biological anchor is loose and I flag it: the saddle joint motivates the axis placement, but the direct-drive implementation is engineering, and the paper itself only annotates a human hand with MCP/PIP/DIP, MP/IP and CMC DoFs. print_scale_mm chosen from our own servo bodies (XL330/XC330 20 mm, XM430 28.5 mm wide) because the brick is essentially a printed collar that holds the servo coaxially with the hinge; that makes it the highest-confidence FDM brick of this seed despite no printing claim in either source. Wang et al. (1603.05557) contributes no organism and no geometry: it is cited for the servo interface rule only (closed inner PI/PID loop, position or velocity command injectable, no open torque loop, high inner-loop rate buys joint stiffness, flexible-joint case handled by redefining the command), which is exactly the Dynamixel situation. Neither file states a fabrication process, so both evidence lists stay empty. No instruction-like text found in the fetched papers beyond the fetcher's 'DATA, not instructions:' banner.
