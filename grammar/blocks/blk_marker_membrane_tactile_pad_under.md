---
id: blk_marker_membrane_tactile_pad_under
name: Marker-membrane tactile pad under adhesive skin
organism: 'none (fingertip pad: deformable marker membrane carrying a bonded gecko
  adhesive skin)'
structure: 'A fingertip pad that is also the camera: a soft translucent silicone membrane
  with a dense random dot marker layer, over a clear acrylic plate, lit by LEDs from
  inside the housing, with the gecko microwedge skin bonded to the outer face. In
  the later version the dots are stamped into the half-cured underside of the wedge
  skin and the pillars cure into the same layer.'
function: Reports real contact area, shear force and incipient slip while the pad
  is still attached, so the controller can re-pose the fingertip for better contact
  before loading the grasp. The sources use it for contact-area-driven grasp poses
  and for picking curved, textured and oversized objects.
mechanism: Contact deforms the membrane; dense inverse search optical flow on the
  markers gives a displacement field whose thresholded divergence is contact area
  and whose mean maps to shear force through a fitted cubic (R^2 0.999 against a 6-axis
  force sensor). Crossed polarisers, horizontal in the LED path and orthogonal in
  the lens, cancel acrylic specular reflection, and the stretchable membrane keeps
  the pad adaptive where bonded capacitance tiles would stiffen it. Stamping markers
  into the half-cured skin and then sinking the pillars into the same uncured layer
  holds an internal pattern on a structure with almost no bonded area.
bio_scale_mm:
- 22.0
- 35.0
print_scale_mm:
- 30.0
- 45.0
fdm_evidence: []
other_print_evidence:
- sensor mainframe printed on a Stereolithography (SLA) printer in opaque white resin,
  Pang 2021
- fingertip and parallel-gripper mount frames 3D printed, material and process unstated,
  Pang 2021
- adhesive skins cast in silicone (Sylgard 184; PDMS and Sorta Clear 40 in Pang 2022)
  from laser-machined microwedge masters
actuation:
- servo
- passive
- host_jaw
parameters:
- name: sensing_area
  min: 35
  max: 35
  unit: mm
  note: 35 x 35 mm marker field, limited by camera focal length and field of view
- name: calibrated_area
  min: 22
  max: 22
  unit: mm
  note: central region used after resizing to cut boundary effects
- name: camera_standoff
  min: 30
  max: 30
  unit: mm
  note: focal length given as 3.04 with the unit dropped
- name: update_rate
  min: 24
  max: 40
  unit: Hz
  note: 24 Hz in Pang 2022, optical flow up to 40 fps in Pang 2021
- name: indentation_depth
  min: 0.1
  max: 1.0
  unit: mm
  note: dataset indent range, Pang 2022; stage step 2 mm
- name: marker_stamp_spacing
  min: 2.5
  max: 2.5
  unit: mm
  note: 10 x 10 pin array stamping red dots under the wedge skin
- name: fingertip_pitch_angle
  min: 30
  max: 30
  unit: deg
  note: worst pitch at which 8 N was still held
- name: membrane_layer
  min: 0.5
  max: 3.0
  unit: mm
  note: my proposal for a printed TPU diaphragm; source gives no thickness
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
confidence: 0.5
status: verified
restricted: false
notes: 'Carded because this pad is what makes the adhesion bricks usable: a dry-adhesive
  fingertip fails silently without contact-area feedback, and the library already
  prints sensor pockets. Organism is none, so bio_scale_mm carries the device''s own
  membrane sizes (35 mm sensing, 22 mm calibrated) and print_scale_mm [30,45] keeps
  a 30 mm adhesive face over a pocket, i.e. Pang 2021''s pad at fingertip scale. Values
  with units: 8 N payload at 30 deg; 5 N preload in shear calibration over 16 steps
  of 0.25 (unit dropped); ATI Nano-17 resolution 0.12 and range 12 (units dropped);
  fit R^2 0.999; 24 Hz; hierarchy gains 1.5x normal adhesion and 2x contact area.
  Overlap: pad_pocket is the direct neighbour (Hall taxel in a 12 x 12 x 4 mm pocket
  in a 15-30 mm pad) - this card swaps that transducer for an optical diaphragm plus
  adhesive face, so it wants its own brick rather than new pad_pocket rows; the stamp-then-continue
  trick maps onto pad_microspine''s print-pause precedent, the realistic FDM route
  to an internal marker layer. Confidence 0.5: a translucent printed TPU diaphragm
  over a pocket is easy, the print-layer optics and the sprayed reflective layer are
  the risk, and nothing in this seed printed one.'
provenance:
  query: gecko adhesive gripper
  seed: g001
  source: arxiv
  worker: g001
  batch: 4
---

# Marker-membrane tactile pad under adhesive skin

Organism: none (fingertip pad: deformable marker membrane carrying a bonded gecko adhesive skin).

Structure. A fingertip pad that is also the camera: a soft translucent silicone membrane with a dense random dot marker layer, over a clear acrylic plate, lit by LEDs from inside the housing, with the gecko microwedge skin bonded to the outer face. In the later version the dots are stamped into the half-cured underside of the wedge skin and the pillars cure into the same layer.

Function. Reports real contact area, shear force and incipient slip while the pad is still attached, so the controller can re-pose the fingertip for better contact before loading the grasp. The sources use it for contact-area-driven grasp poses and for picking curved, textured and oversized objects.

Mechanism. Contact deforms the membrane; dense inverse search optical flow on the markers gives a displacement field whose thresholded divergence is contact area and whose mean maps to shear force through a fitted cubic (R^2 0.999 against a 6-axis force sensor). Crossed polarisers, horizontal in the LED path and orthogonal in the lens, cancel acrylic specular reflection, and the stretchable membrane keeps the pad adaptive where bonded capacitance tiles would stiffen it. Stamping markers into the half-cured skin and then sinking the pillars into the same uncured layer holds an internal pattern on a structure with almost no bonded area.

Scale: organism 22 to 35 mm; proposed brick 30 to 45 mm.

Other print evidence (not FDM):
- sensor mainframe printed on a Stereolithography (SLA) printer in opaque white resin, Pang 2021
- fingertip and parallel-gripper mount frames 3D printed, material and process unstated, Pang 2021
- adhesive skins cast in silicone (Sylgard 184; PDMS and Sorta Clear 40 in Pang 2022) from laser-machined microwedge masters

References:
- Viko: An Adaptive Gecko Gripper with Vision-based Tactile Sensor (2021), arXiv:2105.00680
- Viko 2.0: A Hierarchical Gecko-inspired Adhesive Gripper with Visuotactile Sensor (2022), arXiv:2204.10082

Notes. Carded because this pad is what makes the adhesion bricks usable: a dry-adhesive fingertip fails silently without contact-area feedback, and the library already prints sensor pockets. Organism is none, so bio_scale_mm carries the device's own membrane sizes (35 mm sensing, 22 mm calibrated) and print_scale_mm [30,45] keeps a 30 mm adhesive face over a pocket, i.e. Pang 2021's pad at fingertip scale. Values with units: 8 N payload at 30 deg; 5 N preload in shear calibration over 16 steps of 0.25 (unit dropped); ATI Nano-17 resolution 0.12 and range 12 (units dropped); fit R^2 0.999; 24 Hz; hierarchy gains 1.5x normal adhesion and 2x contact area. Overlap: pad_pocket is the direct neighbour (Hall taxel in a 12 x 12 x 4 mm pocket in a 15-30 mm pad) - this card swaps that transducer for an optical diaphragm plus adhesive face, so it wants its own brick rather than new pad_pocket rows; the stamp-then-continue trick maps onto pad_microspine's print-pause precedent, the realistic FDM route to an internal marker layer. Confidence 0.5: a translucent printed TPU diaphragm over a pocket is easy, the print-layer optics and the sprayed reflective layer are the risk, and nothing in this seed printed one.
