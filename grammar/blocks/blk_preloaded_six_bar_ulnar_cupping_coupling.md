---
id: blk_preloaded_six_bar_ulnar_cupping_coupling
name: Preloaded six-bar ulnar cupping coupling
organism: Homo sapiens (ring and little fingers; flexible carpometacarpal joints and
  their correlated motion, exactly as the source states it)
structure: 'A palm-mounted compliant transmission: the ground link is fixed to a rack
  driven in rotation by a quasi-direct-drive motor through a pinion, an input link
  sits on a sliding joint biased short by a preloaded spring, an internal four-bar
  parallelogram constrains a rigid body, and equal-length links 4 and 5 constrain
  an output link 3 that flexes the ring finger about its CMC joint through a spatial
  chain. Named motors: CubeMars AKE60-8 exoskeleton-style QDD for the ulnar pair (69
  mm diameter, 35 mm thick, 5 Nm rated, 8:1), SteadyWin GIM3505-08 QDD at thumb and
  index (43 mm, 30 mm, 0.65 Nm, 8:1), KST A08 for index abduction, and Dynamixel XM335-T323-T
  smart servos at the distal joints of fingers 1-3.'
function: 'One motor drives two fingers: under light loads the middle finger is driven
  directly for dexterity while the ring finger mirrors it, and under larger loads
  the middle finger complies while the motor drives the ring finger further downwards
  and inwards toward the centre of the grasp for better closure forces, which the
  authors report as improved grasp closure and up to a 96-fold reduction in heat generation
  during sustained loading.'
mechanism: Below a fingertip-force threshold the preloaded spring stays undeflected,
  links 1 and 2 move together, and links 2 and 3 travel vertically with the rack,
  actuating the middle MCP and the ring MCP/IP on parallel planes of motion. Above
  the threshold the spring deflects, link 2 gains vertical motion relative to link
  1, and through link 6 that motion becomes inward (radial) travel of output link
  3, its path fixed by the equal-length links 4 and 5, so the ring and middle fingers
  actuate on intersecting planes and the palm cups. The threshold is set only by the
  initial tension of the spring, so the same hardware is compliant and dexterous at
  light load and strong at heavy load, with no sensing in the loop.
bio_scale_mm:
- 43.0
- 69.0
print_scale_mm:
- 60.0
- 120.0
fdm_evidence: []
other_print_evidence:
- Berkeley QUAD four-finger hand hardware prototype (11 DoF, 8 DoA, about 1 kg; fabrication
  process not stated in the text available), Davis 2026
actuation:
- servo
- passive
parameters:
- name: palm actuator diameter the coupling must clear
  min: 43
  max: 69
  unit: mm
  note: 'Table I: GIM3505-08 43 mm, GL40 46.5 mm, AKE60-8 69 mm; consolidating two
    fingers onto the largest motor is the point of the design'
- name: palm actuator thickness
  min: 30
  max: 40
  unit: mm
  note: Table I
- name: drive gear ratio
  min: 5.23
  max: 8
  unit: :1
  note: Table I; low ratios preserve backdrivability, reported backdrive force as
    low as 50 g
- name: equal-length links 4 and 5
  min: null
  max: null
  unit: mm
  note: making these equal is what fixes the inward sweep path; the paper gives no
    numeric length
- name: sliding input link 2 deflection travel
  min: null
  max: null
  unit: mm
  note: the extra vertical stroke that is converted into radial sweep; not reported
- name: preload spring tension (sets force threshold)
  min: null
  max: null
  unit: N
  note: stated as tunable via initial spring tension; the threshold value is symbolic
    in the text
- name: pinion radius (input translation = radius x motor angle)
  min: null
  max: null
  unit: mm
  note: not reported; sets stroke-per-degree of the whole coupling
references:
- doi: null
  arxiv: '2609.27240'
  title: A Quasi-Direct-Drive Underactuated Asymmetric Hand for Dexterous and Efficient
    Grasping and Manipulation
  year: 2026
  resolved: true
- doi: null
  arxiv: '2603.08988'
  title: Characterization, Analytical Planning, and Hybrid Force Control for the Inspire
    RH56DFX Hand
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.65
status: parked
restricted: false
notes: 'Overlap: the coupling-by-linkage idea is the same brick as blk_single_servo_linkage_coupled_finger
  (status parked) and partly blk_belt_driven_transverse_wrist_joint in packaging;
  the CMC cupping is anatomically the same ground as blk_articulated_primate_palm_carpus
  and blk_coaxial_direct_driven_thumb_cmc (source of the dxl_wrist brick). New here:
  a force-threshold six-bar with a preloaded sliding link, which no existing card
  carries, plus named servo models and motor envelope numbers useful for the servo-integration
  gap. Counter-evidence kept with it: the Inspire RH56DFX paper (abstract only, arXiv
  2603.08988) shows that underactuated coupled finger linkages make antipodal grasps
  non-trivial and can overshoot their force limit by up to 1618 percent at speed,
  so a cupping coupling of this kind needs a width-to-grasp plan, not just a closure
  command. Organism is human because the source itself grounds the asymmetry in ulnar
  finger roles; brief-02 prefers non-human organisms, but it also forbids inventing
  analogies, and this paper offers no other. bio_scale_mm [43,69] is a labelled stand-in
  (the two palm-actuator diameters that bracket the coupling volume) because the paper
  states only ''approximately human dimensions'' and about 1 kg, with no anatomical
  mm; print_scale_mm [60,120] is my proposal for one coupling brick, and the spring
  preload must be re-tuned at any scale change. No print process or material is stated
  anywhere in the text available to me, hence the empty fdm_evidence.'
provenance:
  query: linkage underactuated hand
  seed: k003
  source: arxiv
  worker: k003
  batch: 2
---

# Preloaded six-bar ulnar cupping coupling

Organism: Homo sapiens (ring and little fingers; flexible carpometacarpal joints and their correlated motion, exactly as the source states it).

Structure. A palm-mounted compliant transmission: the ground link is fixed to a rack driven in rotation by a quasi-direct-drive motor through a pinion, an input link sits on a sliding joint biased short by a preloaded spring, an internal four-bar parallelogram constrains a rigid body, and equal-length links 4 and 5 constrain an output link 3 that flexes the ring finger about its CMC joint through a spatial chain. Named motors: CubeMars AKE60-8 exoskeleton-style QDD for the ulnar pair (69 mm diameter, 35 mm thick, 5 Nm rated, 8:1), SteadyWin GIM3505-08 QDD at thumb and index (43 mm, 30 mm, 0.65 Nm, 8:1), KST A08 for index abduction, and Dynamixel XM335-T323-T smart servos at the distal joints of fingers 1-3.

Function. One motor drives two fingers: under light loads the middle finger is driven directly for dexterity while the ring finger mirrors it, and under larger loads the middle finger complies while the motor drives the ring finger further downwards and inwards toward the centre of the grasp for better closure forces, which the authors report as improved grasp closure and up to a 96-fold reduction in heat generation during sustained loading.

Mechanism. Below a fingertip-force threshold the preloaded spring stays undeflected, links 1 and 2 move together, and links 2 and 3 travel vertically with the rack, actuating the middle MCP and the ring MCP/IP on parallel planes of motion. Above the threshold the spring deflects, link 2 gains vertical motion relative to link 1, and through link 6 that motion becomes inward (radial) travel of output link 3, its path fixed by the equal-length links 4 and 5, so the ring and middle fingers actuate on intersecting planes and the palm cups. The threshold is set only by the initial tension of the spring, so the same hardware is compliant and dexterous at light load and strong at heavy load, with no sensing in the loop.

Scale: organism 43 to 69 mm; proposed brick 60 to 120 mm.

Other print evidence (not FDM):
- Berkeley QUAD four-finger hand hardware prototype (11 DoF, 8 DoA, about 1 kg; fabrication process not stated in the text available), Davis 2026

References:
- A Quasi-Direct-Drive Underactuated Asymmetric Hand for Dexterous and Efficient Grasping and Manipulation (2026), arXiv:2609.27240
- Characterization, Analytical Planning, and Hybrid Force Control for the Inspire RH56DFX Hand (2026), arXiv:2603.08988

Notes. Overlap: the coupling-by-linkage idea is the same brick as blk_single_servo_linkage_coupled_finger (status parked) and partly blk_belt_driven_transverse_wrist_joint in packaging; the CMC cupping is anatomically the same ground as blk_articulated_primate_palm_carpus and blk_coaxial_direct_driven_thumb_cmc (source of the dxl_wrist brick). New here: a force-threshold six-bar with a preloaded sliding link, which no existing card carries, plus named servo models and motor envelope numbers useful for the servo-integration gap. Counter-evidence kept with it: the Inspire RH56DFX paper (abstract only, arXiv 2603.08988) shows that underactuated coupled finger linkages make antipodal grasps non-trivial and can overshoot their force limit by up to 1618 percent at speed, so a cupping coupling of this kind needs a width-to-grasp plan, not just a closure command. Organism is human because the source itself grounds the asymmetry in ulnar finger roles; brief-02 prefers non-human organisms, but it also forbids inventing analogies, and this paper offers no other. bio_scale_mm [43,69] is a labelled stand-in (the two palm-actuator diameters that bracket the coupling volume) because the paper states only 'approximately human dimensions' and about 1 kg, with no anatomical mm; print_scale_mm [60,120] is my proposal for one coupling brick, and the spring preload must be re-tuned at any scale change. No print process or material is stated anywhere in the text available to me, hence the empty fdm_evidence.
