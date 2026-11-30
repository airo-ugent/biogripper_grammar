---
id: blk_two_sided_gripper_finger_friction_facing
name: Two-sided gripper finger friction facing
organism: None reported (ALOHA 2 finger facing; a robot-derived card). The volar-pad-versus-nail-side
  split of a primate digit that I compare it to is proposed by this scout and is not
  stated in these sources.
structure: A polyurethane gripping tape on the inner faces of both fingers, with separate
  tape strips on the outer faces and finger tips that are no longer left rounded.
  The facing is a thin wear layer bonded onto the printed finger skin.
function: The inside grips the object for pinching and for picking up small things;
  the outside is made grippy on purpose so the same finger can push, wipe or hold
  an object against a surface. The team reports that the original tape wore out, so
  the layer also has to be renewable.
mechanism: A soft micro-rough polymer conforms to the object and to the counter-surface,
  raising real contact area, so the same 12.8-27.9 N of jaw force produces much more
  tangential hold; the reproduction report describes the same part as anti-slip tape
  wrapped around the gripper. Friction is placed only where each working direction
  needs it, inside face for pinch and strips outside for outer-side contact, so the
  two faces of one finger do different jobs. Rounding at the fingertip is named as
  the reason small objects could not be picked up, so the edge geometry of the facing,
  not only its material, carries the function.
bio_scale_mm:
- 15.0
- 30.0
print_scale_mm:
- 15.0
- 60.0
fdm_evidence: []
other_print_evidence:
- 3D-printed follower fingers in carbon-fibre nylon that carry the polyurethane facing,
  process unstated (ALOHA 2 Team, 2024)
actuation:
- host_jaw
- servo
- passive
parameters:
- name: inner-face facing coverage
  min: 50
  max: 100
  unit: '%'
  note: proposed; the source says the inside of the gripper is taped but gives no
    area
- name: outer-face strip coverage
  min: 0
  max: 60
  unit: '%'
  note: proposed; the source specifies strips on the outside, not a full facing
- name: facing thickness
  min: 0.2
  max: 1.5
  unit: mm
  note: proposed; tape thickness not reported
- name: fingertip edge radius
  min: 0
  max: 3
  unit: mm
  note: roundness is named as the obstacle to small-object pick-up; no value given,
    so the sweep runs to a land
- name: jaw force behind the facing
  min: 12.8
  max: 27.9
  unit: N
  note: source range for the gripper generations the facing is applied to
- name: facing durometer
  min: null
  max: null
  unit: null
  note: polyurethane tape; hardness not reported
- name: replaceable-cap attachment
  min: null
  max: null
  unit: null
  note: swappable finger attachments exist on the leader units; how the facing itself
    is fixed or renewed is not described
references:
- doi: null
  arxiv: '2405.02292'
  title: 'ALOHA 2: An Enhanced Low-Cost Hardware for Bimanual Teleoperation'
  year: 2024
  resolved: true
- doi: null
  arxiv: '2510.13284'
  title: ALOHA2 Robot Kitchen Application Scenario Reproduction Report
  year: 2025
  resolved: true
tags:
- grasp
- conform
- wipe
confidence: 0.8
status: verified
restricted: false
notes: 'Overlap: same job as brick pad_plain and cards blk_ateline_tail_tip_dermatoglyphic_friction,
  blk_bear_paw_pad_friction_papillae, blk_constrictor_loop_against_high_friction (high-friction
  pad) and blk_squirrel_claw_asperity_hook_lock; the flattened leading edge overlaps
  tip_nail_scoop (blk_primate_fingernail_scooping_edge), and a printed micro-rough
  alternative to tape is pad_bristle territory. The two genuinely new points for the
  library are directional differentiation (different friction inside and outside one
  finger, which is what wiping and scraping with the back of the gripper needs) and
  the wear finding: the tape wore out, which argues for making the friction layer
  a sacrificial renewable shell, consistent with the team''s stated fleet-maintenance
  priority. No FDM evidence: the facing itself is adhesive tape, not a print.'
provenance:
  query: ALOHA teleoperation
  seed: v006
  source: arxiv
  worker: v006
  batch: 2
---

# Two-sided gripper finger friction facing

Organism: None reported (ALOHA 2 finger facing; a robot-derived card). The volar-pad-versus-nail-side split of a primate digit that I compare it to is proposed by this scout and is not stated in these sources..

Structure. A polyurethane gripping tape on the inner faces of both fingers, with separate tape strips on the outer faces and finger tips that are no longer left rounded. The facing is a thin wear layer bonded onto the printed finger skin.

Function. The inside grips the object for pinching and for picking up small things; the outside is made grippy on purpose so the same finger can push, wipe or hold an object against a surface. The team reports that the original tape wore out, so the layer also has to be renewable.

Mechanism. A soft micro-rough polymer conforms to the object and to the counter-surface, raising real contact area, so the same 12.8-27.9 N of jaw force produces much more tangential hold; the reproduction report describes the same part as anti-slip tape wrapped around the gripper. Friction is placed only where each working direction needs it, inside face for pinch and strips outside for outer-side contact, so the two faces of one finger do different jobs. Rounding at the fingertip is named as the reason small objects could not be picked up, so the edge geometry of the facing, not only its material, carries the function.

Scale: organism 15 to 30 mm; proposed brick 15 to 60 mm.

Other print evidence (not FDM):
- 3D-printed follower fingers in carbon-fibre nylon that carry the polyurethane facing, process unstated (ALOHA 2 Team, 2024)

References:
- ALOHA 2: An Enhanced Low-Cost Hardware for Bimanual Teleoperation (2024), arXiv:2405.02292
- ALOHA2 Robot Kitchen Application Scenario Reproduction Report (2025), arXiv:2510.13284

Notes. Overlap: same job as brick pad_plain and cards blk_ateline_tail_tip_dermatoglyphic_friction, blk_bear_paw_pad_friction_papillae, blk_constrictor_loop_against_high_friction (high-friction pad) and blk_squirrel_claw_asperity_hook_lock; the flattened leading edge overlaps tip_nail_scoop (blk_primate_fingernail_scooping_edge), and a printed micro-rough alternative to tape is pad_bristle territory. The two genuinely new points for the library are directional differentiation (different friction inside and outside one finger, which is what wiping and scraping with the back of the gripper needs) and the wear finding: the tape wore out, which argues for making the friction layer a sacrificial renewable shell, consistent with the team's stated fleet-maintenance priority. No FDM evidence: the facing itself is adhesive tape, not a print.
