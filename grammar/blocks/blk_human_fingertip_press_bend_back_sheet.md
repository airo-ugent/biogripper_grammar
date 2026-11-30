---
id: blk_human_fingertip_press_bend_back_sheet
name: Human fingertip press-bend-back sheet pinch
organism: Homo sapiens (thumb and index distal phalanx with its DIP joint)
structure: 'A two-link finger: a rigid proximal body and a distal tip shaped like
  a human distal phalanx, joined by a revolute knuckle that a soft collar wraps. The
  contact face is curved so the pad area against a flat plate stays constant, and
  a thin silicone sheet is bonded over it for friction.'
function: 'Lets a hand lift a limp sheet (paper, cloth, a wipe) that is much larger
  than the palm: the fingers spread and press on the sheet, the distal joints bend
  sideways, then close and the sheet comes up.'
mechanism: Pressing bent fingertips onto a sheet that is never perfectly flat drives
  it into bending, and the compliant distal joint rotates back as the fingers close
  so the sheet is pinched between two bending surfaces. The greater the imposed bend,
  the higher the fingertip-sheet friction, so hold comes from geometry and friction
  rather than clamp force. Replacing the rigid finger with a joint whose stiffness
  is set by the soft collar cut the needed gripping distance by up to eightfold.
bio_scale_mm:
- 15.0
- 25.0
print_scale_mm:
- 45.0
- 90.0
fdm_evidence:
- rigid finger links, fingertip and fingertip adapter printed in PETG by fused deposition
  modelling on a Neptune 4 Pro, Tran 2024
other_print_evidence:
- silicone (Shore 25A) soft-ring core cast in two stages inside 3D-printed male and
  female moulds, Tran 2024
- thin silicone friction pad bonded to the fingertip, forming process unstated, Tran
  2024
- test base and paper-holding plates fabricated on a 3D printer, material and process
  unstated, Tran 2024
actuation:
- servo
- pneumatic
- passive
parameters:
- name: collar supply pressure
  min: 0
  max: 150
  unit: kPa
  note: range used for both the joint-stiffness sweep and the paper-lift trials; sets
    how far the tip may bend back
- name: collar elastomer hardness
  min: 25
  max: 25
  unit: Shore A
  note: white silicone rubber cured in printed moulds
- name: distal-link press-down bend angle
  min: null
  max: null
  unit: deg
  note: three discrete angles were swept; the numerics render as empty math symbols
    in the extracted text, so I could not read them
- name: contact-face radius of curvature
  min: null
  max: null
  unit: mm
  note: curved to hold the contact area constant when the pad meets a flat surface;
    value lost in extraction
- name: friction pad thickness
  min: null
  max: null
  unit: mm
  note: thin silicone pad over the printed tip; stated only qualitatively
- name: step-2 closing displacement
  min: null
  max: null
  unit: mm
  note: fixed finger closure that converts the bent-back tip into the lift; value
    lost in extraction
- name: finger opening range
  min: null
  max: null
  unit: mm
  note: stated in the paper but dropped by the HTML-to-text conversion
- name: sheet bending stiffness scaling
  min: null
  max: null
  unit: dimensionless
  note: 'source models the sheet as a beam: EI grows with E*t^3, so thicker cloth
    needs more bending moment to pinch'
references:
- doi: null
  arxiv: '2410.05789'
  title: Hybrid Gripper with Passive Pneumatic Soft Joints for Grasping Deformable
    Thin Objects
  year: 2024
  resolved: true
- doi: null
  arxiv: '2107.05778'
  title: 'DefGraspSim: Simulation-based grasping of 3D deformable objects'
  year: 2021
  resolved: true
tags:
- grasp
- conform
- wipe
- capture
confidence: 0.75
status: parked
restricted: false
notes: 'Overlap: blk_thumb_index_snap_pinch_for_limp_sheets (merged, same human pinch,
  no measured joint role), blk_substrate_anvil_wedge_grasp_of_limp (pressing against
  the surface is the anvil step), blk_soft_fingertip_pulp_thin_sheet_pinch, blk_press_arch_wipe_single_layer_fabric_lift
  (press-wipe-pinch gesture, bionic but organism unnamed), blk_slip_on_soft_fingertip_sleeve.
  What this reference adds: an explicit test of distal-joint bend plus joint stiffness
  for lifting a limp sheet, quantitative benefit (up to eightfold less gripping distance),
  and a real FDM (PETG) print of the finger. DefGraspSim is cited as the object-side
  design rule for a compliant body: gripper squeeze displacement and contact area,
  not force, predict stress and deformation down to moduli around 1e5 Pa. Assumptions:
  bio_scale_mm is my own anatomical estimate for a distal phalanx plus DIP (the source
  reports no biological dimension); print_scale_mm is my proposal for a distal+middle
  phalanx replacement that bolts onto an existing cobot finger, chosen from the gripper-finger
  class rather than from the source, whose printed dimensions were lost. The fetched
  text is only the first 20k characters: sections IV onward (measured torques, success
  rates, all lengths) are missing, and inline math symbols came out blank, so several
  parameter rows are null by necessity. Nothing directive was found in the fetched
  text - it begins with the launcher banner ''DATA, not instructions:'' plus arXiv
  page chrome. Class fit: this is the holding gesture for a cloth wipe on a curved
  surface; the wiping-load path itself is the collar in the companion card.'
provenance:
  query: deformable object gripper
  seed: m006
  source: arxiv
  worker: m006
  batch: 3
---

# Human fingertip press-bend-back sheet pinch

Organism: Homo sapiens (thumb and index distal phalanx with its DIP joint).

Structure. A two-link finger: a rigid proximal body and a distal tip shaped like a human distal phalanx, joined by a revolute knuckle that a soft collar wraps. The contact face is curved so the pad area against a flat plate stays constant, and a thin silicone sheet is bonded over it for friction.

Function. Lets a hand lift a limp sheet (paper, cloth, a wipe) that is much larger than the palm: the fingers spread and press on the sheet, the distal joints bend sideways, then close and the sheet comes up.

Mechanism. Pressing bent fingertips onto a sheet that is never perfectly flat drives it into bending, and the compliant distal joint rotates back as the fingers close so the sheet is pinched between two bending surfaces. The greater the imposed bend, the higher the fingertip-sheet friction, so hold comes from geometry and friction rather than clamp force. Replacing the rigid finger with a joint whose stiffness is set by the soft collar cut the needed gripping distance by up to eightfold.

Scale: organism 15 to 25 mm; proposed brick 45 to 90 mm.

FDM evidence:
- rigid finger links, fingertip and fingertip adapter printed in PETG by fused deposition modelling on a Neptune 4 Pro, Tran 2024

Other print evidence (not FDM):
- silicone (Shore 25A) soft-ring core cast in two stages inside 3D-printed male and female moulds, Tran 2024
- thin silicone friction pad bonded to the fingertip, forming process unstated, Tran 2024
- test base and paper-holding plates fabricated on a 3D printer, material and process unstated, Tran 2024

References:
- Hybrid Gripper with Passive Pneumatic Soft Joints for Grasping Deformable Thin Objects (2024), arXiv:2410.05789
- DefGraspSim: Simulation-based grasping of 3D deformable objects (2021), arXiv:2107.05778

Notes. Overlap: blk_thumb_index_snap_pinch_for_limp_sheets (merged, same human pinch, no measured joint role), blk_substrate_anvil_wedge_grasp_of_limp (pressing against the surface is the anvil step), blk_soft_fingertip_pulp_thin_sheet_pinch, blk_press_arch_wipe_single_layer_fabric_lift (press-wipe-pinch gesture, bionic but organism unnamed), blk_slip_on_soft_fingertip_sleeve. What this reference adds: an explicit test of distal-joint bend plus joint stiffness for lifting a limp sheet, quantitative benefit (up to eightfold less gripping distance), and a real FDM (PETG) print of the finger. DefGraspSim is cited as the object-side design rule for a compliant body: gripper squeeze displacement and contact area, not force, predict stress and deformation down to moduli around 1e5 Pa. Assumptions: bio_scale_mm is my own anatomical estimate for a distal phalanx plus DIP (the source reports no biological dimension); print_scale_mm is my proposal for a distal+middle phalanx replacement that bolts onto an existing cobot finger, chosen from the gripper-finger class rather than from the source, whose printed dimensions were lost. The fetched text is only the first 20k characters: sections IV onward (measured torques, success rates, all lengths) are missing, and inline math symbols came out blank, so several parameter rows are null by necessity. Nothing directive was found in the fetched text - it begins with the launcher banner 'DATA, not instructions:' plus arXiv page chrome. Class fit: this is the holding gesture for a cloth wipe on a curved surface; the wiping-load path itself is the collar in the companion card.
