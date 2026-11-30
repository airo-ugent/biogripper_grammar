---
id: blk_clutch_locked_phalanx_with_soft_cell
name: Clutch-locked phalanx with soft-cell contact face
organism: None named in the source (bioinspired hybrid gripper; the locking ratchets
  and the tissue-suction effect are abstractions, no species or body part given)
structure: A multi-layer phalanx whose outer contact layer is made of soft cells,
  mounted on a joint that carries several clutching ratchets which can be engaged
  selectively. The phalanx also routes suction to its contact face, and the whole
  assembly is driven by tendons on articulated fingers.
function: It lets one finger hold a set shape under load without continuous actuator
  effort, switch its contact face between cushioning and firm support, and lift very
  thin or very wide sheets that a plain pinch cannot catch. For a cleaning gripper
  this is the catch-the-cloth-edge-then-pull-it-taut step.
mechanism: 'Selective clutching gives four modes, each with its own flexion or extension
  locking torque, so a degree of freedom is removed only against the load direction
  that matters. Because the ratchets act through soft-cell structures the switch is
  tunable rather than binary, which is also what changes the contact stiffness of
  the phalanx face. Suction-lift and suction-pinch add a normal load at the face so
  friction on a limp single layer rises before the joint locks. Reported gains over
  a conventional configuration: grasping force +205.1 percent and enveloping stiffness
  +97.9 percent, demonstrated in six primitives including thin and wide objects.'
bio_scale_mm:
- 1.0
- 150.0
print_scale_mm:
- 20.0
- 90.0
fdm_evidence: []
other_print_evidence: []
actuation:
- tendon
- vacuum
- passive
parameters:
- name: ratchet locking modes
  min: 4
  max: 4
  unit: count
  note: hybrid ratchet joint switches selectively to four modes, Wang 2024
- name: flexion or extension locking torque
  min: null
  max: null
  unit: Nmm
  note: tunable across the four modes but not quantified in the abstract; measure
    per print
- name: grasping force increase
  min: 205.1
  max: 205.1
  unit: percent vs conventional
  note: reported, Wang 2024
- name: enveloping stiffness increase
  min: 97.9
  max: 97.9
  unit: percent vs conventional
  note: reported, Wang 2024
- name: soft-cell wall thickness
  min: 1
  max: 3
  unit: mm
  note: proposed print knob for the contact layer; the source gives no cell dimension
- name: suction contact area
  min: 100
  max: 1000
  unit: mm^2
  note: proposed; sized to hold one fabric ply by normal load alone
- name: grasping primitives
  min: 6
  max: 6
  unit: count
  note: including suction-lift and suction-pinch, Wang 2024
- name: phalanx layers
  min: 2
  max: 4
  unit: count
  note: described as a multi-layer hybrid phalanx; layer count not stated, proposed
    span
references:
- doi: 10.1109/tase.2023.3312296
  arxiv: null
  title: Design and Development of a New Bioinspired Hybrid Robotic Gripper for Multi-Mode
    Robust Grasping
  year: 2024
  resolved: true
tags:
- lock
- stiffen
- grasp
- capture
- wipe
confidence: 0.5
status: verified
restricted: false
notes: 'Weakest organism grounding of the five cards: the source is called bioinspired
  and names no taxon, so bio_scale_mm is not anatomical at all - it is the size class
  of what the gripper holds (single-layer-thin objects up to wide sheets), stated
  in the abstract as extremely thin and wide objects. Fabrication is only ''designed
  and fabricated'', no process, so both print-evidence lists are empty. Two halves
  must be separated when templating: the printable part is the soft-cell contact layer
  plus printed ratchet clutch (overlaps the existing ''Avian digital tendon-locking
  mechanism'' ratchet brick, ''Stiffness-switchable hooked skin friction pad'', ''Hook-and-loop
  cinch strap joint'' and pad_plain caps), and the non-printable part is the suction
  feed. The suction half conflicts with this batch''s adhesion-without-vacuum direction,
  which is the main reason for the 0.5 confidence; keep it only as a locking contact-stiffness
  brick if vacuum is excluded. Also overlaps ''Press-arch wipe single-layer fabric
  lift'', ''Fingertip suction single-point adhesion'', ''Suction cup nested in slender
  finger'' and ''Fabric ply buckling-limited layer catch''.'
provenance:
  query: gripper design textile single layer pinch
  seed: m007
  source: s2
  worker: m007
  batch: 3
---

# Clutch-locked phalanx with soft-cell contact face

Organism: None named in the source (bioinspired hybrid gripper; the locking ratchets and the tissue-suction effect are abstractions, no species or body part given).

Structure. A multi-layer phalanx whose outer contact layer is made of soft cells, mounted on a joint that carries several clutching ratchets which can be engaged selectively. The phalanx also routes suction to its contact face, and the whole assembly is driven by tendons on articulated fingers.

Function. It lets one finger hold a set shape under load without continuous actuator effort, switch its contact face between cushioning and firm support, and lift very thin or very wide sheets that a plain pinch cannot catch. For a cleaning gripper this is the catch-the-cloth-edge-then-pull-it-taut step.

Mechanism. Selective clutching gives four modes, each with its own flexion or extension locking torque, so a degree of freedom is removed only against the load direction that matters. Because the ratchets act through soft-cell structures the switch is tunable rather than binary, which is also what changes the contact stiffness of the phalanx face. Suction-lift and suction-pinch add a normal load at the face so friction on a limp single layer rises before the joint locks. Reported gains over a conventional configuration: grasping force +205.1 percent and enveloping stiffness +97.9 percent, demonstrated in six primitives including thin and wide objects.

Scale: organism 1 to 150 mm; proposed brick 20 to 90 mm.

References:
- Design and Development of a New Bioinspired Hybrid Robotic Gripper for Multi-Mode Robust Grasping (2024), doi:10.1109/tase.2023.3312296

Notes. Weakest organism grounding of the five cards: the source is called bioinspired and names no taxon, so bio_scale_mm is not anatomical at all - it is the size class of what the gripper holds (single-layer-thin objects up to wide sheets), stated in the abstract as extremely thin and wide objects. Fabrication is only 'designed and fabricated', no process, so both print-evidence lists are empty. Two halves must be separated when templating: the printable part is the soft-cell contact layer plus printed ratchet clutch (overlaps the existing 'Avian digital tendon-locking mechanism' ratchet brick, 'Stiffness-switchable hooked skin friction pad', 'Hook-and-loop cinch strap joint' and pad_plain caps), and the non-printable part is the suction feed. The suction half conflicts with this batch's adhesion-without-vacuum direction, which is the main reason for the 0.5 confidence; keep it only as a locking contact-stiffness brick if vacuum is excluded. Also overlaps 'Press-arch wipe single-layer fabric lift', 'Fingertip suction single-point adhesion', 'Suction cup nested in slender finger' and 'Fabric ply buckling-limited layer catch'.
