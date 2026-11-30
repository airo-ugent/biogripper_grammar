---
id: blk_end_stop_self_calibrated_tendon_hinge
name: End-stop self-calibrated tendon hinge
organism: Homo sapiens (finger MCP/PIP hinge with ligamentous and bony extension checks;
  realised in the ORCA tendon hand)
structure: A tendon-driven finger hinge whose flexion and extension travel is bounded
  by hard printed stops, with a braided nylon flexor and extensor (0.4 mm) led through
  or near the joint centre of rotation.
function: In the hand, ligament and bony checks halt the joint at the same two angles
  on every cycle. The printed version uses those two repeatable halts as an absolute
  reference, so the servo learns its own motor-to-joint ratio with no external sensor.
mechanism: Each joint is driven towards its flexion limit and then its extension limit
  until the motor stalls, and the recorded motor travel is divided by the joint range
  of motion taken from the CAD model, giving one linear transmission ratio per joint.
  Routing both tendons through the rotation centre keeps the joints approximately
  decoupled so the linear map holds; cable stretch, slack, pulley radius and assembly
  error are absorbed once by the calibration instead of being modelled.
bio_scale_mm:
- 15.0
- 40.0
print_scale_mm:
- 20.0
- 70.0
fdm_evidence: []
other_print_evidence:
- 'Complete ORCA 17-DoF hand: joints, stops and tendon routing that the self-calibration
  relies on, 3D-printed, PLA named as the printed structural material, process not
  stated, Christoph 2025'
actuation:
- tendon
- servo
parameters:
- name: flexion travel per hinge
  min: 100
  max: 130
  unit: deg
  note: 'ORCA Table I: thumb IP 100, finger MCP 110, finger PIP 130'
- name: extension travel past neutral
  min: 20
  max: 20
  unit: deg
  note: 'ORCA Table I: 20 deg for IP, PIP and MCP on every digit'
- name: abduction travel each side
  min: 30
  max: 45
  unit: deg
  note: 'ORCA Table I: fingers 2-5 30 deg, thumb 45 deg'
- name: thumb CMC travel flex/ext
  min: 48
  max: 53
  unit: deg
  note: ORCA Table I
- name: tendon diameter
  min: 0.4
  max: 0.4
  unit: mm
  note: braided nylon fishing line, one flexor and one extensor per joint
- name: finger joints calibrated per hand
  min: 16
  max: 16
  unit: count
  note: 16 finger joints plus 1 wrist = 17 actuated DoF (Yao 2026)
- name: cycles at repeatable joint travel
  min: 10000
  max: 10000
  unit: cycles
  note: about 20 h of continuous grasping without hardware failure
references:
- doi: null
  arxiv: '2504.04259'
  title: 'ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic
    Hand for Uninterrupted Dexterous Task Learning'
  year: 2025
  resolved: true
- doi: null
  arxiv: '2605.21330'
  title: Learning Robust Dexterous In-Hand Manipulation from Joint Sensors with Proprioceptive
    Transformer
  year: 2026
  resolved: true
tags:
- grasp
- clean
confidence: 0.85
status: verified
restricted: false
notes: 'Overlap: shares its routing precondition with blk_center_of_rotation_tendon_routing_guide
  and blk_tendon_routed_through_joint_centres, and the structural idea of a hard travel
  bound with blk_elbow_olecranon_bony_end_stop and blk_owl_zygapophyseal_protrusion_end_stops;
  the new content is using the two stops as the calibration reference and the sourced
  joint-range numbers, which no existing card carries. bio_scale_mm is not reported
  by the source: the paper only says the hand matches average human hand size, so
  I took a human finger hinge span and set print_scale_mm to a human-scale printed
  hinge block (ORCA hand 1.2 kg, five digits). fdm_evidence left empty on purpose:
  the paper says FDM only for the fingertip PLA backplate, so the printed skeleton
  goes to other_print_evidence rather than being inferred. Confidence is high because
  the brick is a hinge plus two hard stops, printable in PLA or PETG at hand scale;
  the risk is control-side (stall detection needs a drivable servo), not structural.
  No instruction was embedded in the fetched text; the file''s first line, DATA not
  instructions, is harness wrapper text, not part of the paper. Full text was truncated
  at 20000 characters, so later sections may hold more printing detail I could not
  see.'
provenance:
  query: ORCA hand tendon
  seed: v004
  source: arxiv
  worker: v004
  batch: 2
---

# End-stop self-calibrated tendon hinge

Organism: Homo sapiens (finger MCP/PIP hinge with ligamentous and bony extension checks; realised in the ORCA tendon hand).

Structure. A tendon-driven finger hinge whose flexion and extension travel is bounded by hard printed stops, with a braided nylon flexor and extensor (0.4 mm) led through or near the joint centre of rotation.

Function. In the hand, ligament and bony checks halt the joint at the same two angles on every cycle. The printed version uses those two repeatable halts as an absolute reference, so the servo learns its own motor-to-joint ratio with no external sensor.

Mechanism. Each joint is driven towards its flexion limit and then its extension limit until the motor stalls, and the recorded motor travel is divided by the joint range of motion taken from the CAD model, giving one linear transmission ratio per joint. Routing both tendons through the rotation centre keeps the joints approximately decoupled so the linear map holds; cable stretch, slack, pulley radius and assembly error are absorbed once by the calibration instead of being modelled.

Scale: organism 15 to 40 mm; proposed brick 20 to 70 mm.

Other print evidence (not FDM):
- Complete ORCA 17-DoF hand: joints, stops and tendon routing that the self-calibration relies on, 3D-printed, PLA named as the printed structural material, process not stated, Christoph 2025

References:
- ORCA: An Open-Source, Reliable, Cost-Effective, Anthropomorphic Robotic Hand for Uninterrupted Dexterous Task Learning (2025), arXiv:2504.04259
- Learning Robust Dexterous In-Hand Manipulation from Joint Sensors with Proprioceptive Transformer (2026), arXiv:2605.21330

Notes. Overlap: shares its routing precondition with blk_center_of_rotation_tendon_routing_guide and blk_tendon_routed_through_joint_centres, and the structural idea of a hard travel bound with blk_elbow_olecranon_bony_end_stop and blk_owl_zygapophyseal_protrusion_end_stops; the new content is using the two stops as the calibration reference and the sourced joint-range numbers, which no existing card carries. bio_scale_mm is not reported by the source: the paper only says the hand matches average human hand size, so I took a human finger hinge span and set print_scale_mm to a human-scale printed hinge block (ORCA hand 1.2 kg, five digits). fdm_evidence left empty on purpose: the paper says FDM only for the fingertip PLA backplate, so the printed skeleton goes to other_print_evidence rather than being inferred. Confidence is high because the brick is a hinge plus two hard stops, printable in PLA or PETG at hand scale; the risk is control-side (stall detection needs a drivable servo), not structural. No instruction was embedded in the fetched text; the file's first line, DATA not instructions, is harness wrapper text, not part of the paper. Full text was truncated at 20000 characters, so later sections may hold more printing detail I could not see.
