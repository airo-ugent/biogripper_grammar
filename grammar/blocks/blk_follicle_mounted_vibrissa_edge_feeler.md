---
id: blk_follicle_mounted_vibrissa_edge_feeler
name: Follicle-mounted vibrissa edge feeler
organism: Rodentia (Rattus norvegicus mystacial vibrissae)
structure: A whisker is a tapered, comparatively stiff filament set in a compliant
  follicle-sinus capsule with its own muscles, so the shaft rotates slightly in its
  socket and the animal measures base bending rather than tip position. The brick
  is a single conical filament, root about 1-3 mm tapering to a few tenths of a millimetre
  over 15-40 mm, bonded into a compliant socket on the leading face of a fingertip.
function: A rodent locates an edge, a gap or a step and then tracks it while moving,
  ahead of the face and without looking at it. On a gripper it reports the cloth edge
  or corner in front of the pad, in the region the jaw itself occludes from any camera
  or skin sensor.
mechanism: When the shaft touches the raised cloth edge the filament bends, and base
  deflection or strain is monotone in contact position along the sweep; because the
  shaft is tapered, contact further up the shaft also changes effective stiffness,
  so one signal gives both edge position and progress along it. A pair of feelers
  on opposing jaws brackets the edge and feeds the same proportional control law the
  pad-imaging systems use to hold an edge at a fixed height during sliding. Being
  a slender probe, it also dips into a fold or seam and reports whether the layer
  ahead is single before the pad commits.
bio_scale_mm:
- 15.0
- 40.0
print_scale_mm:
- 45.0
- 80.0
fdm_evidence: []
other_print_evidence: []
actuation:
- passive
- host_jaw
- other
parameters:
- name: exposed shaft length
  min: 15
  max: 40
  unit: mm
  note: rat macrovibrissa scale; sets the reach ahead of the jaw
- name: root diameter
  min: 1
  max: 3
  unit: mm
  note: design range for a self-supporting printed taper
- name: tip diameter
  min: 0.2
  max: 0.6
  unit: mm
  note: fine enough to catch a cloth edge, blunt enough not to snag weave
- name: socket embed depth
  min: 2
  max: 5
  unit: mm
  note: potting or interference fit in the compliant socket
- name: compliant socket thickness
  min: 2
  max: 6
  unit: mm
  note: TPU wall that acts as the follicle hinge
- name: standoff ahead of pad
  min: 5
  max: 20
  unit: mm
  note: keeps the feeler outside the occlusion shadow of the jaw
- name: paired feeler spacing
  min: 10
  max: 40
  unit: mm
  note: one per jaw, or two on one jaw to triangulate the edge
- name: sweep amplitude
  min: 5
  max: 20
  unit: deg
  note: passive drag sweep from the wrist, or a small base actuator ('other')
references:
- doi: null
  arxiv: '2212.05108'
  title: Visuotactile Affordances for Cloth Manipulation with Local Control
  year: 2022
  resolved: true
- doi: null
  arxiv: '2603.10609'
  title: Learning Bimanual Cloth Manipulation with Vision-based Tactile Sensing via
    Single Robotic Arm
  year: 2026
  resolved: true
- doi: null
  arxiv: '2306.05902'
  title: Augmenting Off-the-Shelf Grippers with Tactile Sensing
  year: 2023
  resolved: true
tags:
- reach
- grasp
- capture
- clean
confidence: 0.7
status: verified
restricted: false
notes: 'Weakest evidence link in this set: no hit in this seed uses a filament probe,
  all sensing systems here are area pads, so only the control rationale (edge pose
  held by proportional control; vision occluded by the gripper; sub-millimetre edge
  localisation) transfers. The vibrissa biology is general knowledge, not in these
  references. Printability of FDM filaments should come from this batch''s own seeds
  s090 (3D printed hair) and s095 (3D printed hair FDM stringing bristles), which
  carry the printed-evidence requirement; overlap with pad_bristle is structural (single
  filament vs array). Main risk to flag: a passive feeler still needs a readout (embedded
  strain gauge, joint current, or the arm''s force-torque sensing) or it is only a
  bumper.'
provenance:
  query: cloth edge tactile
  seed: s184
  source: arxiv
  worker: s184
  batch: 1
---

# Follicle-mounted vibrissa edge feeler

Organism: Rodentia (Rattus norvegicus mystacial vibrissae).

Structure. A whisker is a tapered, comparatively stiff filament set in a compliant follicle-sinus capsule with its own muscles, so the shaft rotates slightly in its socket and the animal measures base bending rather than tip position. The brick is a single conical filament, root about 1-3 mm tapering to a few tenths of a millimetre over 15-40 mm, bonded into a compliant socket on the leading face of a fingertip.

Function. A rodent locates an edge, a gap or a step and then tracks it while moving, ahead of the face and without looking at it. On a gripper it reports the cloth edge or corner in front of the pad, in the region the jaw itself occludes from any camera or skin sensor.

Mechanism. When the shaft touches the raised cloth edge the filament bends, and base deflection or strain is monotone in contact position along the sweep; because the shaft is tapered, contact further up the shaft also changes effective stiffness, so one signal gives both edge position and progress along it. A pair of feelers on opposing jaws brackets the edge and feeds the same proportional control law the pad-imaging systems use to hold an edge at a fixed height during sliding. Being a slender probe, it also dips into a fold or seam and reports whether the layer ahead is single before the pad commits.

Scale: organism 15 to 40 mm; proposed brick 45 to 80 mm.

References:
- Visuotactile Affordances for Cloth Manipulation with Local Control (2022), arXiv:2212.05108
- Learning Bimanual Cloth Manipulation with Vision-based Tactile Sensing via Single Robotic Arm (2026), arXiv:2603.10609
- Augmenting Off-the-Shelf Grippers with Tactile Sensing (2023), arXiv:2306.05902

Notes. Weakest evidence link in this set: no hit in this seed uses a filament probe, all sensing systems here are area pads, so only the control rationale (edge pose held by proportional control; vision occluded by the gripper; sub-millimetre edge localisation) transfers. The vibrissa biology is general knowledge, not in these references. Printability of FDM filaments should come from this batch's own seeds s090 (3D printed hair) and s095 (3D printed hair FDM stringing bristles), which carry the printed-evidence requirement; overlap with pad_bristle is structural (single filament vs array). Main risk to flag: a passive feeler still needs a readout (embedded strain gauge, joint current, or the arm's force-torque sensing) or it is only a bumper.
