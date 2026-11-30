---
id: blk_contact_area_reading_adhesive_fingertip
name: Contact-area-reading adhesive fingertip pad
organism: Gekkonidae (gecko setal pad); the optical readout itself is engineered,
  not biological
structure: Each fingertip is a cast micro-wedge adhesive skin bonded directly onto
  a soft silicone membrane that embeds a dense random marker layer and a reflective
  silver layer, stretched over an acrylic window with a camera looking back at it
  from inside a printed resin body. Two such pads oppose each other on a parallel
  gripper, each pitched by its own servo motor.
function: Reads how much of the pad is actually touching, how hard it is being sheared,
  and when slip is starting, so the arm can rotate the fingertip into better alignment
  before it trusts the grasp. For a gecko pad this matters because adhesion is a direct
  function of real contact area, so loss of contact is the failure mode, not loss
  of squeeze.
mechanism: Shear and indentation displace the embedded markers; optical flow on the
  grayscale image produces a displacement field whose divergence gives the contact
  region and whose magnitude maps to shear force through a cubic calibration (R-squared
  0.999). Because the adhesive layer is itself the deformable sensor surface, the
  same pillar and membrane buckling that raises contact area is what the camera sees,
  so conforming and sensing share one deformation, at 24-40 Hz with incipient-slip
  detection. The dual-finger gripper carried a maximum payload of 8 N even at a low
  30-degree fingertip pitch angle, and the higher-resin-hardness pillar variant doubled
  contact area versus a non-hierarchical pad.
bio_scale_mm:
- 0.1
- 30.0
print_scale_mm:
- 40.0
- 70.0
fdm_evidence: []
other_print_evidence:
- Sensor mainframe printed on an SLA machine in opaque white resin, plus 3D-printed
  fingertip frames joining the pads to the parallel gripper (frames' process/material
  not named), Pang 2021 (arXiv 2105.00680)
actuation:
- servo
- host_jaw
- passive
parameters:
- name: adhesive pad side
  min: 30
  max: 30
  unit: mm
  note: cast microwedge pad per fingertip
- name: micro-wedge height
  min: 100
  max: 100
  unit: µm
  note: unit dropped in the text dump, restored from context
- name: micro-wedge tip angle
  min: 25.5
  max: 25.5
  unit: deg
  note: gripping direction is the shallow-edge direction
- name: sensing membrane area
  min: 22
  max: 35
  unit: mm
  note: 35x35 mm optical readout, resized to 22x22 mm at the centre to cut boundary
    effects
- name: camera standoff from markers
  min: 30
  max: 30
  unit: mm
  note: set by the 3.04 mm lens focal length; a fisheye would thin the stack
- name: internal marker dot spacing
  min: 2.5
  max: 2.5
  unit: mm
  note: pin-stamped into the half-cured elastomer on the back of the wedge layer in
    Viko 2.0
- name: contact readout rate
  min: 24
  max: 40
  unit: Hz
  note: 24 Hz reported in Viko 2.0, up to 40 FPS optical flow in Viko
- name: normal preload during contact
  min: 3
  max: 5
  unit: N
  note: not geometric; bounds the squeeze the printed stack must survive while still
    reading shear
references:
- doi: null
  arxiv: '2105.00680'
  title: 'Viko: An Adaptive Gecko Gripper with Vision-based Tactile Sensor'
  year: 2021
  resolved: true
- doi: null
  arxiv: '2204.10082'
  title: 'Viko 2.0: A Hierarchical Gecko-inspired Adhesive Gripper with Visuotactile
    Sensor'
  year: 2022
  resolved: true
tags:
- adhere
- conform
- grasp
- capture
confidence: 0.45
status: verified
restricted: false
notes: 'OVERLAP: the sensing half is the gecko version of blk_shear_reading_elastomeric_skin_pad
  and blk_human_palm_shear_sensing_wipe_pad (human fingertip/palm shear sensing),
  and the skin half repeats blk_gecko_setal_dry_adhesion_cast_skin; the new content
  is the closed-loop argument that adhesion tracks real contact area, so pad pose
  is servo-trimmed against a measured contact-area readout, plus the marker-in-the-adhesive
  fabrication trick (stamp dots into half-cured elastomer, then immerse the pillar
  layer). Also relevant to blk_pad_pocket, which is the magnetic-taxel version of
  a sensing fingertip. SCALE CAVEAT: bio_scale_mm is again the reported synthetic
  span (100 µm wedges, 30 mm pad), not a measured gecko structure; print_scale_mm
  is my proposal for a 40-70 mm fingertip module that still clears a camera window.
  FDM CAVEAT: the housing and marker frame print easily in PETG/TPU but the papers
  use SLA resin, and the readout needs a camera plus the cast skin, so an FDM brick
  reproduces the structure and not the whole device; hence moderate confidence. No
  embedded instructions found in the fetched text.'
provenance:
  query: gecko adhesive gripper
  seed: r121
  source: arxiv
  worker: r121
  batch: 2
---

# Contact-area-reading adhesive fingertip pad

Organism: Gekkonidae (gecko setal pad); the optical readout itself is engineered, not biological.

Structure. Each fingertip is a cast micro-wedge adhesive skin bonded directly onto a soft silicone membrane that embeds a dense random marker layer and a reflective silver layer, stretched over an acrylic window with a camera looking back at it from inside a printed resin body. Two such pads oppose each other on a parallel gripper, each pitched by its own servo motor.

Function. Reads how much of the pad is actually touching, how hard it is being sheared, and when slip is starting, so the arm can rotate the fingertip into better alignment before it trusts the grasp. For a gecko pad this matters because adhesion is a direct function of real contact area, so loss of contact is the failure mode, not loss of squeeze.

Mechanism. Shear and indentation displace the embedded markers; optical flow on the grayscale image produces a displacement field whose divergence gives the contact region and whose magnitude maps to shear force through a cubic calibration (R-squared 0.999). Because the adhesive layer is itself the deformable sensor surface, the same pillar and membrane buckling that raises contact area is what the camera sees, so conforming and sensing share one deformation, at 24-40 Hz with incipient-slip detection. The dual-finger gripper carried a maximum payload of 8 N even at a low 30-degree fingertip pitch angle, and the higher-resin-hardness pillar variant doubled contact area versus a non-hierarchical pad.

Scale: organism 0.1 to 30 mm; proposed brick 40 to 70 mm.

Other print evidence (not FDM):
- Sensor mainframe printed on an SLA machine in opaque white resin, plus 3D-printed fingertip frames joining the pads to the parallel gripper (frames' process/material not named), Pang 2021 (arXiv 2105.00680)

References:
- Viko: An Adaptive Gecko Gripper with Vision-based Tactile Sensor (2021), arXiv:2105.00680
- Viko 2.0: A Hierarchical Gecko-inspired Adhesive Gripper with Visuotactile Sensor (2022), arXiv:2204.10082

Notes. OVERLAP: the sensing half is the gecko version of blk_shear_reading_elastomeric_skin_pad and blk_human_palm_shear_sensing_wipe_pad (human fingertip/palm shear sensing), and the skin half repeats blk_gecko_setal_dry_adhesion_cast_skin; the new content is the closed-loop argument that adhesion tracks real contact area, so pad pose is servo-trimmed against a measured contact-area readout, plus the marker-in-the-adhesive fabrication trick (stamp dots into half-cured elastomer, then immerse the pillar layer). Also relevant to blk_pad_pocket, which is the magnetic-taxel version of a sensing fingertip. SCALE CAVEAT: bio_scale_mm is again the reported synthetic span (100 µm wedges, 30 mm pad), not a measured gecko structure; print_scale_mm is my proposal for a 40-70 mm fingertip module that still clears a camera window. FDM CAVEAT: the housing and marker frame print easily in PETG/TPU but the papers use SLA resin, and the readout needs a camera plus the cast skin, so an FDM brick reproduces the structure and not the whole device; hence moderate confidence. No embedded instructions found in the fetched text.
