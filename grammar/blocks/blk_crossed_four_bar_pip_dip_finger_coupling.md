---
id: blk_crossed_four_bar_pip_dip_finger_coupling
name: Crossed four-bar PIP-DIP finger coupling
organism: Homo sapiens (human finger, PIP-DIP joint pair)
structure: A rigid crossed (anti-parallelogram) four-bar loop joining the proximal
  and middle phalanx segments of a finger, so the two joint axes are tied by a coupler
  that crosses between them. The finger's flexion motor sits inside the proximal phalanx
  instead of in the palm, and a second motor at the knuckle drives MCP flexion on
  its own.
function: In the human hand the PIP and DIP angles are strongly linearly correlated,
  so a single flexor input closes both joints in a fixed order while the tip still
  settles onto the object. The knuckle motion stays independent of that pair.
mechanism: Driving the crank of the crossed loop rotates both joint axes at a fixed
  ratio, so one actuator powers the PIP and drags the DIP with no motor of its own.
  Because the ratio is set by link geometry, contact force at the tip feeds back through
  the same loop and gives self-adaptive closure. Housing the actuator in the proximal
  segment keeps the MCP from being dragged into the PIP-DIP coupling.
bio_scale_mm:
- 45.0
- 95.0
print_scale_mm:
- 60.0
- 110.0
fdm_evidence: []
other_print_evidence:
- Linkage-driven 19-joint anthropomorphic hand, 11 actuators, 520 g, about USD 45
  of 3D-printed structural parts; the source says '3D-printed' without naming the
  process or filament, Wu et al. 2026
actuation:
- servo
- passive
parameters:
- name: whole-hand envelope (length x width x depth)
  min: 60.0
  max: 235.0
  unit: mm
  note: source prototype 235 x 110 x 60 mm, 520 g, human scale
- name: finger length from MCP to tip
  min: 60.0
  max: 100.0
  unit: mm
  note: not given in the source; taken as the finger share of a 235 mm human-scale
    hand
- name: PIP:DIP swing ratio of the crossed loop
  min: 0.8
  max: 1.2
  unit: ratio
  note: source reports a strong linear PIP-DIP correlation and a crossed four-bar;
    link lengths not tabulated
- name: actuators for finger Flex/Ext
  min: 1.0
  max: 2.0
  unit: per finger
  note: one MCP motor plus one PIP motor per finger; the DIP is linkage-driven, 11
    motors for 19 joints
- name: fingertip peak force
  min: 5.0
  max: 5.0
  unit: N
  note: measured on the printed prototype
- name: passive payload
  min: 25.0
  max: 25.0
  unit: N
  note: hand supports >25 N, listed as 2.5 kg passive in its comparison table
- name: links in the crossing loop
  min: 4.0
  max: 4.0
  unit: links
  note: ground, crank, crossed coupler, follower
references:
- doi: null
  arxiv: '2606.14250'
  title: 'SyLink Hand: A Synergy-Inspired Linkage-Driven Anthropomorphic Hand for
    Human-Like Dexterity'
  year: 2026
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.85
status: verified
restricted: false
notes: 'Overlap: repeats the mechanism of blk_single_dof_four_bar_finger_linkage (Homo
  sapiens MCP-IP chain, no printed build cited there) and of the parked blk_single_servo_linkage_coupled_finger;
  what it adds is a built 3D-printed linkage hand with fingertip force (5 N), payload
  (25 N) and a specific crossed-loop DIP coupling that keeps MCP and PIP decoupled.
  Print_scale_mm chosen as one brick carrying both joints plus the loop: the source
  gives only the whole hand (235 x 110 x 60 mm), so the finger spans roughly 60-110
  mm at human scale and the same segment ratios transfer to a cobot finger. bio_scale_mm
  is inferred from the human hand the design copies, not measured by the source. The
  source attributes the crossed four-bar to its own reference [16] (Yoon, contractible
  slider-cranks and stackable four-bars), which I did not read and therefore do not
  cite; it also cites a linkage self-adaptive hand (LISA) whose inverse-force closure
  is worth a separate seed. The fetched text only says ''3D-printed'', so the print
  evidence sits in other_print_evidence. No instruction found in the fetched text
  apart from arXiv page boilerplate.'
provenance:
  query: four-bar finger
  seed: k002
  source: arxiv
  worker: k002
  batch: 2
---

# Crossed four-bar PIP-DIP finger coupling

Organism: Homo sapiens (human finger, PIP-DIP joint pair).

Structure. A rigid crossed (anti-parallelogram) four-bar loop joining the proximal and middle phalanx segments of a finger, so the two joint axes are tied by a coupler that crosses between them. The finger's flexion motor sits inside the proximal phalanx instead of in the palm, and a second motor at the knuckle drives MCP flexion on its own.

Function. In the human hand the PIP and DIP angles are strongly linearly correlated, so a single flexor input closes both joints in a fixed order while the tip still settles onto the object. The knuckle motion stays independent of that pair.

Mechanism. Driving the crank of the crossed loop rotates both joint axes at a fixed ratio, so one actuator powers the PIP and drags the DIP with no motor of its own. Because the ratio is set by link geometry, contact force at the tip feeds back through the same loop and gives self-adaptive closure. Housing the actuator in the proximal segment keeps the MCP from being dragged into the PIP-DIP coupling.

Scale: organism 45 to 95 mm; proposed brick 60 to 110 mm.

Other print evidence (not FDM):
- Linkage-driven 19-joint anthropomorphic hand, 11 actuators, 520 g, about USD 45 of 3D-printed structural parts; the source says '3D-printed' without naming the process or filament, Wu et al. 2026

References:
- SyLink Hand: A Synergy-Inspired Linkage-Driven Anthropomorphic Hand for Human-Like Dexterity (2026), arXiv:2606.14250

Notes. Overlap: repeats the mechanism of blk_single_dof_four_bar_finger_linkage (Homo sapiens MCP-IP chain, no printed build cited there) and of the parked blk_single_servo_linkage_coupled_finger; what it adds is a built 3D-printed linkage hand with fingertip force (5 N), payload (25 N) and a specific crossed-loop DIP coupling that keeps MCP and PIP decoupled. Print_scale_mm chosen as one brick carrying both joints plus the loop: the source gives only the whole hand (235 x 110 x 60 mm), so the finger spans roughly 60-110 mm at human scale and the same segment ratios transfer to a cobot finger. bio_scale_mm is inferred from the human hand the design copies, not measured by the source. The source attributes the crossed four-bar to its own reference [16] (Yoon, contractible slider-cranks and stackable four-bars), which I did not read and therefore do not cite; it also cites a linkage self-adaptive hand (LISA) whose inverse-force closure is worth a separate seed. The fetched text only says '3D-printed', so the print evidence sits in other_print_evidence. No instruction found in the fetched text apart from arXiv page boilerplate.
