---
id: blk_yielding_finger_driven_zero_offset_pinch
name: Yielding finger-driven zero-offset pinch
organism: Homo sapiens (thumb versus index-middle precision pinch, stabilised by ring
  and little fingers)
structure: Two opposed jaw carriages each ride their own low-friction slide so the
  pinch point sits in line with the driving digits instead of behind a pistol grip.
  An integrated support grip below the jaws acts as a mechanical fulcrum, and the
  remaining fingers wrap it to share the load.
function: 'In the hand, the digits that power a precision pinch are the same ones
  that feel it, so force is graded without watching and load spreads across the whole
  hand. In a handheld gripper this gives haptic transparency: contact is sensed at
  the jaw tip rather than reported back through gears.'
mechanism: Each jaw yields directly to its driving finger, so the aperture follows
  the natural pinch motion with no motor-driven resistance and no gear backlash sitting
  between finger and object. Bringing the contact point close to the fulcrum minimises
  the moment arm, which is what keeps the structure stiff enough for a roughly 2 kg
  payload while a sharpened tip still reaches into confined spaces. The support grip
  also sits under the jaws, so the hand rides above the contact point and the approach
  is biased overhead, a geometry a robot arm can actually reproduce.
bio_scale_mm:
- 20.0
- 70.0
print_scale_mm:
- 60.0
- 130.0
fdm_evidence: []
other_print_evidence:
- YUBI finger-driven gripper, 3D-printed parts, material and process unstated, Ohkawa
  et al. 2026 (arXiv 2606.10244)
- UMI handheld parallel-jaw gripper body with soft 3D-printed fingers, process unstated,
  Chi/Xu et al. 2024 (arXiv 2402.10329)
actuation:
- host_jaw
- passive
- servo
parameters:
- name: pinch-point offset behind the driving finger
  min: 0
  max: 10
  unit: mm
  note: removing the pistol-grip offset is YUBI's stated goal; no number given, so
    this is a print-template proposal
- name: moment arm, contact point to fulcrum
  min: 15
  max: 45
  unit: mm
  note: minimised for stiffness at the ~2 kg design payload (YUBI 2026); range proposed
    for a printed carriage
- name: module mass
  min: 150
  max: 350
  unit: g
  note: 'sourced: YUBI 200 g gripper + 119 g VR controller = 319 g, against 780 g
    for the UMI pistol grip'
- name: design payload
  min: 0.5
  max: 2.0
  unit: kg
  note: YUBI states a design payload of roughly 2 kg, which drove the dimensionally
    stable geometry
- name: jaw aperture travel
  min: 0
  max: 80
  unit: mm
  note: YUBI measures aperture with a magnetic encoder at 100 Hz but reports no travel
    range; range is my proposal for a parallel-jaw carriage
- name: slide play or backlash
  min: 0.1
  max: 0.4
  unit: mm
  note: proposal; YUBI attributes lost fine control to mechanical backlash in geared
    pistol-grip UMIs, so the print must land in a low-play slide
- name: tip taper half-angle
  min: 10
  max: 35
  unit: deg
  note: YUBI's 'sharpened fingertip geometry' for fine-grained parallel-jaw work such
    as box assembly and cable insertion; angle is my proposal
references:
- doi: null
  arxiv: '2606.10244'
  title: 'YUBI: Yielding Universal Bidigital Interface for Bimanual Dexterous Manipulation
    at Scale'
  year: 2026
  resolved: true
- doi: null
  arxiv: '2402.10329'
  title: 'Universal Manipulation Interface: In-The-Wild Robot Teaching Without In-The-Wild
    Robots'
  year: 2024
  resolved: true
- doi: null
  arxiv: '2505.21864'
  title: 'DexUMI: Using Human Hand as the Universal Manipulation Interface for Dexterous
    Manipulation'
  year: 2025
  resolved: true
tags:
- grasp
- conform
- reach
confidence: 0.72
status: verified
restricted: false
notes: 'Overlap: blk_thumb_saddle_cmc_opposition_joint and blk_human_fingertip_pulp_pad_for_pinch
  cover the biology side and blk_single_servo_linkage_coupled_finger the geared side;
  this card adds the printed robotic implementation of a zero-offset yielding carriage
  with its mass and payload numbers, which none of them carry. Yielding means the
  compliance is in the drive path being absent, not in an elastic element, so it is
  the servo-integrated-hand counterpart to the compliant-tip bricks. Sources say ''3D
  printed'' without naming filament or FDM, so nothing sits in fdm_evidence. bio_scale_mm
  is the human precision-pinch span, an estimate; the sources are robotics papers
  and report device mass, not digit dimensions. Confidence is capped by slide tolerance:
  a printed carriage that glides freely without play is the hard part, and TPU rails
  galling PETG is a real risk. No embedded instructions found in the fetched text.'
provenance:
  query: Universal Manipulation Interface
  seed: v008
  source: arxiv
  worker: v008
  batch: 2
---

# Yielding finger-driven zero-offset pinch

Organism: Homo sapiens (thumb versus index-middle precision pinch, stabilised by ring and little fingers).

Structure. Two opposed jaw carriages each ride their own low-friction slide so the pinch point sits in line with the driving digits instead of behind a pistol grip. An integrated support grip below the jaws acts as a mechanical fulcrum, and the remaining fingers wrap it to share the load.

Function. In the hand, the digits that power a precision pinch are the same ones that feel it, so force is graded without watching and load spreads across the whole hand. In a handheld gripper this gives haptic transparency: contact is sensed at the jaw tip rather than reported back through gears.

Mechanism. Each jaw yields directly to its driving finger, so the aperture follows the natural pinch motion with no motor-driven resistance and no gear backlash sitting between finger and object. Bringing the contact point close to the fulcrum minimises the moment arm, which is what keeps the structure stiff enough for a roughly 2 kg payload while a sharpened tip still reaches into confined spaces. The support grip also sits under the jaws, so the hand rides above the contact point and the approach is biased overhead, a geometry a robot arm can actually reproduce.

Scale: organism 20 to 70 mm; proposed brick 60 to 130 mm.

Other print evidence (not FDM):
- YUBI finger-driven gripper, 3D-printed parts, material and process unstated, Ohkawa et al. 2026 (arXiv 2606.10244)
- UMI handheld parallel-jaw gripper body with soft 3D-printed fingers, process unstated, Chi/Xu et al. 2024 (arXiv 2402.10329)

References:
- YUBI: Yielding Universal Bidigital Interface for Bimanual Dexterous Manipulation at Scale (2026), arXiv:2606.10244
- Universal Manipulation Interface: In-The-Wild Robot Teaching Without In-The-Wild Robots (2024), arXiv:2402.10329
- DexUMI: Using Human Hand as the Universal Manipulation Interface for Dexterous Manipulation (2025), arXiv:2505.21864

Notes. Overlap: blk_thumb_saddle_cmc_opposition_joint and blk_human_fingertip_pulp_pad_for_pinch cover the biology side and blk_single_servo_linkage_coupled_finger the geared side; this card adds the printed robotic implementation of a zero-offset yielding carriage with its mass and payload numbers, which none of them carry. Yielding means the compliance is in the drive path being absent, not in an elastic element, so it is the servo-integrated-hand counterpart to the compliant-tip bricks. Sources say '3D printed' without naming filament or FDM, so nothing sits in fdm_evidence. bio_scale_mm is the human precision-pinch span, an estimate; the sources are robotics papers and report device mass, not digit dimensions. Confidence is capped by slide tolerance: a printed carriage that glides freely without play is the hard part, and TPU rails galling PETG is a real risk. No embedded instructions found in the fetched text.
