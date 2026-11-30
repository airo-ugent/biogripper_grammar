---
id: blk_scale_matched_distributed_compliance
name: Scale-matched distributed compliance hand
organism: 'Homo sapiens (relaxed human adult hand: skin, finger joints, wrist)'
structure: 'Three compliance elements nested by displacement scale: a soft elastomer
  skin over a rigid contact core (about 1 mm), a swappable series spring in the finger''s
  MCP flexor tendon (about 10 mm), and wrist-level compliance between arm and hand
  (about 100 mm). In the ADAPT Hand the skin is Ecoflex 20, the stiff comparison skin
  is PLA thin-coated in Ecoflex 20 to hold friction constant, and the wrist element
  is realised by impedance control rather than hardware.'
function: 'Each element absorbs a different kind of error, so replayed open-loop waypoints
  still work: the skin stabilises contact, the springy joint adapts fingertip pose,
  the wrist conditions whole-hand motion. Reported outcomes were 93 percent success
  over 24 items spanning a few to hundreds of millimetres in a constrained environment
  and 97 percent over 500-plus automated grasps, with grasp types self-selecting by
  object geometry.'
mechanism: Tuning each element's magnitude to the relaxed human value makes its force-displacement
  curve plateau, so the fingertip exerts near-constant force over large displacement
  and open-loop force error stays small; deliberately overdriving a compliant joint
  position then acts as crude force control against an unknown surface. A softer skin
  deforms into a larger real contact area and roughly doubles usable shear force at
  the same motion, which is what a wiping, sliding or finger-gaiting stroke lives
  on. Where the match is broken (rigid skin 10 to 40 times stiffer, rigid finger about
  30 times stiffer) shear force, turn angle and gait count all fall, and the hand
  stops self-organising into a suitable grasp.
bio_scale_mm:
- 10.0
- 100.0
print_scale_mm:
- 45.0
- 80.0
fdm_evidence: []
other_print_evidence:
- Ecoflex 20 soft skin over a rigid structure, and a rigid PLA skin thin-coated in
  Ecoflex 20 for the matched comparison; process not stated for either (ADAPT Hand,
  Junge and Hughes 2024)
actuation:
- tendon
- servo
- passive
parameters:
- name: skin (contact) displacement scale
  min: 1
  max: 1
  unit: mm
  note: the 0.1 cm band in Fig. 1A; governs contact stability and shear
- name: finger displacement scale
  min: 10
  max: 10
  unit: mm
  note: the 1 cm band; governs pose adaptation at the joint
- name: wrist displacement scale
  min: 100
  max: 100
  unit: mm
  note: the 10 cm band; this is the travel a wrist mount must be able to take
- name: skin stiffness mismatch penalty
  min: 10
  max: 40
  unit: x human
  note: how much stiffer the rigid PLA skin is than the human-matched Ecoflex 20 skin
- name: finger stiffness mismatch penalty
  min: 30
  max: 30
  unit: x human
  note: average stiffness of the rigid finger, made by simply removing the series
    spring
- name: shear force gain from matched skin
  min: 2
  max: 2
  unit: x
  note: soft skin typically produced about twice the shear force of the rigid skin
    in the sliding tests
- name: series spring swapability
  min: null
  max: null
  unit: null
  note: no spring rate reported; the brick rule is that stiffness is set by an interchangeable
    element, so a template should offer 2-3 spring/lattice inserts
- name: item size span grasped open-loop
  min: null
  max: null
  unit: mm
  note: stated qualitatively as 'a few to 100s of millimetres' over 24 items; no numeric
    bounds in the part of the paper read
references:
- doi: null
  arxiv: '2404.05262'
  title: Robust Anthropomorphic Robotic Manipulation through Biomimetic Distributed
    Compliance
  year: 2024
  resolved: true
- doi: null
  arxiv: '2609.30889'
  title: 'PHASE: Compliance-Enabled Tactile Phase Retrieval for Few-Shot Insertion
    Learning'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2511.04679'
  title: 'GentleHumanoid: Learning Upper-body Compliance for Contact-rich Human and
    Object Interaction'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2111.10488'
  title: Imitation and Supervised Learning of Compliance for Robotic Assembly
  year: 2021
  resolved: true
tags:
- conform
- grasp
- wipe
confidence: 0.6
status: verified
restricted: false
notes: 'This is a sizing and tuning rule for a compliant mount more than a single
  geometry, so confidence is moderate: one brick cannot hold all three scales, but
  it can hold the 100 mm wrist band as a lattice that yields at centimetre travel
  and keeps a plateau force. Overlaps: blk_human_finger_tri_layer_stiffness_gradient,
  blk_graded_joint_wrap_stiffness_taper and blk_elephant_trunk_graded_stiffness_sections
  (graded stiffness in one element, not a scale ladder with reported mismatch ratios);
  blk_muscle_tendon_series_elastic_joint (the same swappable series spring, here used
  to tune compliance by substitution); blk_shear_loaded_elastomer_pad_rcc_mount (compliant
  mount that takes shear, but no magnitude-matching criterion). What this card adds
  over those is quantitative: three named displacement bands plus the 10-40x and 30x
  penalties and the near-constant-force plateau as the acceptance target for a printed
  TPU element. Two caveats: the ADAPT wrist compliance is impedance control, not hardware,
  so nothing in the seed prints the 100 mm element and a brick must carry it; and
  the soft shear result is skin, not wrist, included here because the same magnitude-matching
  argument is what sets a mount''s yield travel. Extra references (2609.30889, 2511.04679,
  2111.10488) are abstracts only, cited as the software-compliance side of the same
  argument, none of them printable. Only the first ~20k characters of the ADAPT paper
  were available (Sections 1 to 2.3), so its fabrication section was not read and
  no FDM claim is made for it.'
provenance:
  query: wrist compliance
  seed: r145
  source: arxiv
  worker: r145
  batch: 2
---

# Scale-matched distributed compliance hand

Organism: Homo sapiens (relaxed human adult hand: skin, finger joints, wrist).

Structure. Three compliance elements nested by displacement scale: a soft elastomer skin over a rigid contact core (about 1 mm), a swappable series spring in the finger's MCP flexor tendon (about 10 mm), and wrist-level compliance between arm and hand (about 100 mm). In the ADAPT Hand the skin is Ecoflex 20, the stiff comparison skin is PLA thin-coated in Ecoflex 20 to hold friction constant, and the wrist element is realised by impedance control rather than hardware.

Function. Each element absorbs a different kind of error, so replayed open-loop waypoints still work: the skin stabilises contact, the springy joint adapts fingertip pose, the wrist conditions whole-hand motion. Reported outcomes were 93 percent success over 24 items spanning a few to hundreds of millimetres in a constrained environment and 97 percent over 500-plus automated grasps, with grasp types self-selecting by object geometry.

Mechanism. Tuning each element's magnitude to the relaxed human value makes its force-displacement curve plateau, so the fingertip exerts near-constant force over large displacement and open-loop force error stays small; deliberately overdriving a compliant joint position then acts as crude force control against an unknown surface. A softer skin deforms into a larger real contact area and roughly doubles usable shear force at the same motion, which is what a wiping, sliding or finger-gaiting stroke lives on. Where the match is broken (rigid skin 10 to 40 times stiffer, rigid finger about 30 times stiffer) shear force, turn angle and gait count all fall, and the hand stops self-organising into a suitable grasp.

Scale: organism 10 to 100 mm; proposed brick 45 to 80 mm.

Other print evidence (not FDM):
- Ecoflex 20 soft skin over a rigid structure, and a rigid PLA skin thin-coated in Ecoflex 20 for the matched comparison; process not stated for either (ADAPT Hand, Junge and Hughes 2024)

References:
- Robust Anthropomorphic Robotic Manipulation through Biomimetic Distributed Compliance (2024), arXiv:2404.05262
- PHASE: Compliance-Enabled Tactile Phase Retrieval for Few-Shot Insertion Learning (2026), arXiv:2609.30889
- GentleHumanoid: Learning Upper-body Compliance for Contact-rich Human and Object Interaction (2025), arXiv:2511.04679
- Imitation and Supervised Learning of Compliance for Robotic Assembly (2021), arXiv:2111.10488

Notes. This is a sizing and tuning rule for a compliant mount more than a single geometry, so confidence is moderate: one brick cannot hold all three scales, but it can hold the 100 mm wrist band as a lattice that yields at centimetre travel and keeps a plateau force. Overlaps: blk_human_finger_tri_layer_stiffness_gradient, blk_graded_joint_wrap_stiffness_taper and blk_elephant_trunk_graded_stiffness_sections (graded stiffness in one element, not a scale ladder with reported mismatch ratios); blk_muscle_tendon_series_elastic_joint (the same swappable series spring, here used to tune compliance by substitution); blk_shear_loaded_elastomer_pad_rcc_mount (compliant mount that takes shear, but no magnitude-matching criterion). What this card adds over those is quantitative: three named displacement bands plus the 10-40x and 30x penalties and the near-constant-force plateau as the acceptance target for a printed TPU element. Two caveats: the ADAPT wrist compliance is impedance control, not hardware, so nothing in the seed prints the 100 mm element and a brick must carry it; and the soft shear result is skin, not wrist, included here because the same magnitude-matching argument is what sets a mount's yield travel. Extra references (2609.30889, 2511.04679, 2111.10488) are abstracts only, cited as the software-compliance side of the same argument, none of them printable. Only the first ~20k characters of the ADAPT paper were available (Sections 1 to 2.3), so its fabrication section was not read and no FDM claim is made for it.
