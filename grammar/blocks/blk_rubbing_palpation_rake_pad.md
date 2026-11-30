---
id: blk_rubbing_palpation_rake_pad
name: Rubbing palpation rake pad
organism: Homo sapiens (human hand, active digital exploration)
structure: Blunt compliant ribs on the pad of a finger that is pressed against a harder
  opposing surface and swept across whatever is clamped between them. The brick is
  a small ribbed TPU pad on one jaw against a smooth stiff counter-pad on the other.
function: Before committing to a lift, the hand tells itself how many sheets are pinched
  and whether the grasp caught a true edge or a fold; robots fail cloth tasks for
  exactly this reason. A rubbing pass after grasping classified the number of grasped
  cloth layers with 98.21 percent test accuracy in the closest robotic version.
mechanism: Sheets clamped as one block move together and shear uniformly, while loosely
  stacked sheets slide past each other, so tangential force, skin deformation pattern
  and optical flow all grow with layer count. A short oscillatory stroke of a few
  millimetres at a modest normal preload therefore converts a static pinch into a
  dynamic measurement, and the earlier onset of the imprint in a thicker stack gives
  the same answer from the closing stroke alone. The printed part is only the ribbed
  pad and its stiff counterpart; the stroke can come from the arm, from the jaw, or
  from an eccentric on a small servo.
bio_scale_mm:
- 12.0
- 22.0
print_scale_mm:
- 25.0
- 45.0
fdm_evidence: []
other_print_evidence:
- Optical tactile pad skins (DenseTact 2.0 elastomer guides) on a custom gripper used
  for the rubbing motion, process not stated in the text read, Dhawan et al. 2024
actuation:
- passive
- host_jaw
- servo
- other
parameters:
- name: rib height
  min: 0.8
  max: 2.5
  unit: mm
  note: design range; tall enough to penetrate a cloth napkin surface without piercing
    it
- name: rib pitch
  min: 2
  max: 5
  unit: mm
  note: design range
- name: rib tip radius
  min: 0.3
  max: 1
  unit: mm
  note: blunt radii protect the media and resist cutting
- name: ribs per patch
  min: 3
  max: 8
  unit: count
  note: across a 25-40 mm pad
- name: rub amplitude
  min: 2
  max: 8
  unit: mm
  note: design range; the source's rubbing stroke is not quantified in the abstract
    read
- name: rub frequency
  min: 1
  max: 5
  unit: Hz
  note: design range, kept slow enough to avoid lifting the media out of the grip
- name: normal preload
  min: 2
  max: 8
  unit: N
  note: design range; the source limits motor effort to avoid excessive normal force
    on fabric
- name: counter-pad hardness
  min: 30
  max: 95
  unit: Shore A
  note: PETG or PLA stiff spine at the hard end, TPU at the soft end
references:
- doi: null
  arxiv: '2409.09849'
  title: Dynamic Layer Detection of Thin Materials using DenseTact Optical Tactile
    Sensors
  year: 2024
  resolved: true
- doi: null
  arxiv: '2212.05108'
  title: Visuotactile Affordances for Cloth Manipulation with Local Control
  year: 2022
  resolved: true
- doi: null
  arxiv: '2306.05902'
  title: Augmenting Off-the-Shelf Grippers with Tactile Sensing
  year: 2023
  resolved: true
tags:
- brush
- capture
- grasp
- clean
- wipe
confidence: 0.6
status: verified
restricted: false
notes: 'Overlap: pad_bristle (structure) and pad_scales (directional ribs), plus the
  wipe/brush-station targets M4. The biological framing is the sources'' own: ''anthropomorphic
  rubbing motion'' (2409.09849) and the earlier imprint onset for multi-layer grasps
  (2212.05108); no biological reference for human palpation exists in this seed''s
  hits, and rodent palmar or mole nasal-ray palpation would need a separate reference
  from seeds such as s049. Doubt: the layer count has to be read from something, so
  a bare printed rake only helps if paired with pad_pocket, a Hall array or the arm''s
  force-torque sensor; preload and stroke values are design ranges, not source numbers.'
provenance:
  query: cloth edge tactile
  seed: s184
  source: arxiv
  worker: s184
  batch: 1
---

# Rubbing palpation rake pad

Organism: Homo sapiens (human hand, active digital exploration).

Structure. Blunt compliant ribs on the pad of a finger that is pressed against a harder opposing surface and swept across whatever is clamped between them. The brick is a small ribbed TPU pad on one jaw against a smooth stiff counter-pad on the other.

Function. Before committing to a lift, the hand tells itself how many sheets are pinched and whether the grasp caught a true edge or a fold; robots fail cloth tasks for exactly this reason. A rubbing pass after grasping classified the number of grasped cloth layers with 98.21 percent test accuracy in the closest robotic version.

Mechanism. Sheets clamped as one block move together and shear uniformly, while loosely stacked sheets slide past each other, so tangential force, skin deformation pattern and optical flow all grow with layer count. A short oscillatory stroke of a few millimetres at a modest normal preload therefore converts a static pinch into a dynamic measurement, and the earlier onset of the imprint in a thicker stack gives the same answer from the closing stroke alone. The printed part is only the ribbed pad and its stiff counterpart; the stroke can come from the arm, from the jaw, or from an eccentric on a small servo.

Scale: organism 12 to 22 mm; proposed brick 25 to 45 mm.

Other print evidence (not FDM):
- Optical tactile pad skins (DenseTact 2.0 elastomer guides) on a custom gripper used for the rubbing motion, process not stated in the text read, Dhawan et al. 2024

References:
- Dynamic Layer Detection of Thin Materials using DenseTact Optical Tactile Sensors (2024), arXiv:2409.09849
- Visuotactile Affordances for Cloth Manipulation with Local Control (2022), arXiv:2212.05108
- Augmenting Off-the-Shelf Grippers with Tactile Sensing (2023), arXiv:2306.05902

Notes. Overlap: pad_bristle (structure) and pad_scales (directional ribs), plus the wipe/brush-station targets M4. The biological framing is the sources' own: 'anthropomorphic rubbing motion' (2409.09849) and the earlier imprint onset for multi-layer grasps (2212.05108); no biological reference for human palpation exists in this seed's hits, and rodent palmar or mole nasal-ray palpation would need a separate reference from seeds such as s049. Doubt: the layer count has to be read from something, so a bare printed rake only helps if paired with pad_pocket, a Hall array or the arm's force-torque sensor; preload and stroke values are design ranges, not source numbers.
