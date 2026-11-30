---
id: blk_hermit_crab_rim_hook_shell_swap
name: Hermit-crab rim-hook shell swap
organism: Paguroidea (hermit crabs), Paguridae and Diogenidae; Pagurus and Clibanarius
  spp.
structure: Inside the borrowed gastropod shell the animal holds on not with the walking
  legs it stands on but with a pair of modified posterior legs and a chitinised maxilliped
  that press outward against the inner face of the aperture rim, while the soft spiral
  abdomen wraps along the whorl behind them.
function: It anchors a shell-less, soft-bodied animal inside a reusable shelter it
  did not build, and lets it back out, try other shells and move into a new one as
  it grows, with no permanent attachment to any of them.
mechanism: 'The hooks bear radially outward on the rim, so an axial pull-out is resisted
  by friction that rises with the pull itself - a self-tightening catch rather than
  an adhesive. Slackening the legs collapses the grip radially and the whole shelter
  comes straight off, so retention is strong in one direction and fully releasable
  in another. For a brick, the sponge cup is the shell: an outward-pressing printed
  TPU hook plug catches the cup''s inner rim and releases by radial collapse.'
bio_scale_mm:
- 8.0
- 45.0
print_scale_mm:
- 25.0
- 60.0
fdm_evidence: []
other_print_evidence:
- Sponge block carried on a UR7e by a 3D-printed mounting adapter with no specialised
  mechanism, material and process unstated, Lu et al. 2026
actuation:
- passive
- host_jaw
- tendon
parameters:
- name: Hook protrusion past plug body
  min: 1.0
  max: 4.0
  unit: mm
  note: radial bite behind the rim of a sponge or cloth cup; my choice, no source
    value
- name: Hooks per plug
  min: 2
  max: 4
  unit: count
  note: the crab's paired striding legs plus maxilliped; scaled to a printable plug
- name: Plug collapse stroke to release
  min: 1.5
  max: 5.0
  unit: mm
  note: radial travel needed to clear the rim; derived from hook protrusion
- name: Holder taper / wedge angle
  min: 3
  max: 12
  unit: deg
  note: self-tightening wedge like the shell whorl; chosen, not sourced
- name: Wiping normal force to resist
  min: 5
  max: 45
  unit: N
  note: range actually applied by Tsuji et al. 2025 with force-torque feedback; the
    grip must not creep at the top of it
- name: Media family one holder must fit
  min: 9
  max: 9
  unit: count
  note: Tsuji et al. 2025 used 9 custom sponges, 3 stiffness x 3 friction levels
- name: Swap time budget
  min: null
  max: null
  unit: s
  note: not reported by any seed source; the swap is the point of the brick
references:
- doi: null
  arxiv: '2608.00730'
  title: 'Push-Wiper: Toward General-Purpose Robotic Cleaning across Varied Stains
    and Surfaces with Segmented Pushing Trajectories'
  year: 2026
  resolved: true
- doi: 10.1109/lra.2024.3497713
  arxiv: '2505.06451'
  title: 'Adaptive Wiping: Adaptive contact-rich manipulation through few-shot imitation
    learning with Force-Torque feedback and pre-trained object representations'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2309.04640'
  title: Few-Shot Learning of Force-Based Motions From Demonstration Through Pre-training
    of Haptic Representation
  year: 2023
  resolved: true
tags:
- grasp
- lock
- wipe
- clean
confidence: 0.6
status: verified
restricted: false
notes: 'PROVENANCE: no paper in this seed names any organism, so the crab biology
  is my own zoological grounding, not a source claim; bio_scale_mm (aperture-grip
  span of intertidal hermit crabs) is general knowledge, not reported by these hits.
  The cited papers supply only the requirement: a consumable medium that must be swapped
  and reused (Lu 2026 self-cleaning primitives) and a 3x3 family of sponge stiffness
  and friction that one holder must accept (Tsuji 2025), also 5-45 N working load.
  Overlaps: blk_sponge_tool_sheath_on_tapered_probe (dolphin sponge sheath on a taper)
  is friction along the length with no deliberate release; blk_swappable_printed_thumb_angle_insert
  and blk_replaceable_nail_lip_for_thin_card_scoop swap rigid printed parts, not a
  loaded consumable. This card''s new content is the rim-catch from inside with radial-collapse
  release, which is what a spent sponge needs. Print scale 25-60 mm chosen as a plug
  occupying one jaw of a cobot gripper and carrying a 40-60 mm sponge cup. No FDM
  evidence exists in the seed: the only print is an unstated-process adapter, filed
  under other_print_evidence.'
provenance:
  query: sponge wiping robot
  seed: m005
  source: arxiv
  worker: m005
  batch: 3
---

# Hermit-crab rim-hook shell swap

Organism: Paguroidea (hermit crabs), Paguridae and Diogenidae; Pagurus and Clibanarius spp..

Structure. Inside the borrowed gastropod shell the animal holds on not with the walking legs it stands on but with a pair of modified posterior legs and a chitinised maxilliped that press outward against the inner face of the aperture rim, while the soft spiral abdomen wraps along the whorl behind them.

Function. It anchors a shell-less, soft-bodied animal inside a reusable shelter it did not build, and lets it back out, try other shells and move into a new one as it grows, with no permanent attachment to any of them.

Mechanism. The hooks bear radially outward on the rim, so an axial pull-out is resisted by friction that rises with the pull itself - a self-tightening catch rather than an adhesive. Slackening the legs collapses the grip radially and the whole shelter comes straight off, so retention is strong in one direction and fully releasable in another. For a brick, the sponge cup is the shell: an outward-pressing printed TPU hook plug catches the cup's inner rim and releases by radial collapse.

Scale: organism 8 to 45 mm; proposed brick 25 to 60 mm.

Other print evidence (not FDM):
- Sponge block carried on a UR7e by a 3D-printed mounting adapter with no specialised mechanism, material and process unstated, Lu et al. 2026

References:
- Push-Wiper: Toward General-Purpose Robotic Cleaning across Varied Stains and Surfaces with Segmented Pushing Trajectories (2026), arXiv:2608.00730
- Adaptive Wiping: Adaptive contact-rich manipulation through few-shot imitation learning with Force-Torque feedback and pre-trained object representations (2025), doi:10.1109/lra.2024.3497713
- Few-Shot Learning of Force-Based Motions From Demonstration Through Pre-training of Haptic Representation (2023), arXiv:2309.04640

Notes. PROVENANCE: no paper in this seed names any organism, so the crab biology is my own zoological grounding, not a source claim; bio_scale_mm (aperture-grip span of intertidal hermit crabs) is general knowledge, not reported by these hits. The cited papers supply only the requirement: a consumable medium that must be swapped and reused (Lu 2026 self-cleaning primitives) and a 3x3 family of sponge stiffness and friction that one holder must accept (Tsuji 2025), also 5-45 N working load. Overlaps: blk_sponge_tool_sheath_on_tapered_probe (dolphin sponge sheath on a taper) is friction along the length with no deliberate release; blk_swappable_printed_thumb_angle_insert and blk_replaceable_nail_lip_for_thin_card_scoop swap rigid printed parts, not a loaded consumable. This card's new content is the rim-catch from inside with radial-collapse release, which is what a spent sponge needs. Print scale 25-60 mm chosen as a plug occupying one jaw of a cobot gripper and carrying a 40-60 mm sponge cup. No FDM evidence exists in the seed: the only print is an unstated-process adapter, filed under other_print_evidence.
