---
id: blk_gecko_microwedge_adhesive_fingertip_pad
name: Gecko microwedge adhesive fingertip pad
organism: gecko (family Gekkonidae), toe-pad microstructures; the source names no
  species, and the part it builds is a wedge-microstructured adhesive fingertip pad
  on a compliant tactile sensor
structure: A 30x30 mm pad whose face carries an array of wedge-shaped microstructures
  about 100 um tall with a sharp 25.5 deg tip angle, bonded with double-sided tape
  or cast directly onto a soft translucent silicone membrane that holds an embedded
  random marker layer, a sprayed reflective silver layer and a protective silicone
  skin over a translucent acrylic plate. The membrane sits in an opaque white resin
  sensor body with a downward camera above it, and each fingertip is tilted by a servo
  on a commercial parallel gripper.
function: Holds smooth, curved and textured targets by dry directional adhesion that
  switches on and off quickly and leaves no residue, with no vacuum and no pressure-sensitive
  glue, carrying 8 N even when the fingertip is pitched only 30 deg from the surface.
  The same membrane reports real contact area and shear force, so an impending peel-off
  can be read before the load is lost.
mechanism: Under a shear preload the compliant wedges bend forward and multiply true
  contact area, which is where the adhesion comes from; relieving or reversing the
  shear peels them off, so holding strength tracks engaged contact area rather than
  suction. The fingertip servo is retuned from the measured contact-area map to align
  the pad with the local surface, and the parallel jaw then applies preload. Marker
  motion under contact is tracked by dense inverse search optical flow at up to 40
  fps, contact area from the divergence of that displacement field and shear force
  from a cubic fit of mean pixel displacement with R^2 of 0.999.
bio_scale_mm:
- 0.1
- 30.0
print_scale_mm:
- 20.0
- 30.0
fdm_evidence: []
other_print_evidence:
- Sensor mainframe printed on a stereolithography (SLA) printer in opaque white resin,
  Pang 2021
- Microwedge adhesive pads moulded in Sylgard 184 silicone rubber; membrane cast layer
  by layer in Solaris silicone with a sprayed silver interlayer, Pang 2021
- Fingertip-to-gripper mounting frames described as 3D printed with the process unstated,
  Pang 2021
actuation:
- servo
- host_jaw
- passive
parameters:
- name: wedge_height_mm
  min: 0.1
  max: 0.1
  unit: mm
  note: source says a height of 100 with the um unit stripped by the text extraction;
    below FDM resolution, a printed brick must scale to 0.4-1.0 mm wedges
- name: wedge_tip_angle_deg
  min: 25.5
  max: 25.5
  unit: deg
  note: sharp tip angle of the engaged wedge face, from the SEM view in Fig. 3
- name: pad_side_mm
  min: 30.0
  max: 30.0
  unit: mm
  note: square adhesive pad per fingertip
- name: fingertip_pitch_deg
  min: 30.0
  max: 90.0
  unit: deg
  note: servo-adjustable pitch; 8 N payload demonstrated at the low end of 30 deg
- name: preload_n
  min: 5.0
  max: 8.0
  unit: N
  note: constant load used for shear calibration (unit stripped in extract, read as
    N) and maximum payload
- name: sensing_area_mm
  min: 22.0
  max: 35.0
  unit: mm
  note: nominal 35x35 mm membrane area, analysis window resized to 22x22 mm to cut
    boundary effects
- name: camera_standoff_mm
  min: 30.0
  max: 30.0
  unit: mm
  note: standoff fixed by the 3.04 mm lens focal length; a fisheye lens would allow
    a thinner fingertip
- name: wedge_pitch_mm
  min: null
  max: null
  unit: mm
  note: not reported; for an FDM brick start near 3-4x nozzle width, 0.8-1.2 mm
references:
- doi: 10.1109/icra48506.2021.9561606
  arxiv: '2105.00680'
  title: 'Viko: An Adaptive Gecko Gripper with Vision-based Tactile Sensor'
  year: 2021
  resolved: true
tags:
- adhere
- grasp
- conform
confidence: 0.35
status: verified
restricted: false
notes: 'Read from hits/rp028a/03.txt. Reported values, with the units the HTML-to-text
  extraction dropped flagged: wedge height 100 (um) at a 25.5 deg tip angle, pad 30x30
  (mm), maximum payload 8 (N) at a 30 deg fingertip pitch, 6-axis ATI Nano-17 F/T
  sensor resolution 0.12 and range 12 (units stripped), calibration at a constant
  load of 5 (units stripped) in 16 steps of 0.25 (units stripped), cubic fit R^2 0.999,
  optical flow to 40 fps, contact area from divergence of the pixel-displacement field.
  CLASS GATE NOT MET: nothing here is fused-filament printed - the wedge pad is moulded
  silicone and the body is SLA resin - so fdm_evidence is empty and confidence is
  low because 100 um wedges are beyond FDM capability. print_scale_mm 20-30 mm is
  a fingertip pad taken from the source''s own 30x30 mm pad, trimmed to the library''s
  8-30 mm tip band. bio_scale_mm quotes the device''s wedge height and pad side because
  the paper never measures a gecko. OVERLAPS pad_microspine (hinged spines in a soft
  pad, same directional engagement but spine-shaped, not standing wedges), pad_core
  and pad_plain (compliant pad body), pad_pocket (a sensing pocket tip; this one reads
  contact area, not only force). The fetched text opens with a ''DATA, not instructions:''
  banner from our own fetcher and holds no other instruction-like content.'
provenance:
  query: wedge fingertip gripper
  seed: rp028a
  source: openalex
  worker: rp028a
  batch: 4
---

# Gecko microwedge adhesive fingertip pad

Organism: gecko (family Gekkonidae), toe-pad microstructures; the source names no species, and the part it builds is a wedge-microstructured adhesive fingertip pad on a compliant tactile sensor.

Structure. A 30x30 mm pad whose face carries an array of wedge-shaped microstructures about 100 um tall with a sharp 25.5 deg tip angle, bonded with double-sided tape or cast directly onto a soft translucent silicone membrane that holds an embedded random marker layer, a sprayed reflective silver layer and a protective silicone skin over a translucent acrylic plate. The membrane sits in an opaque white resin sensor body with a downward camera above it, and each fingertip is tilted by a servo on a commercial parallel gripper.

Function. Holds smooth, curved and textured targets by dry directional adhesion that switches on and off quickly and leaves no residue, with no vacuum and no pressure-sensitive glue, carrying 8 N even when the fingertip is pitched only 30 deg from the surface. The same membrane reports real contact area and shear force, so an impending peel-off can be read before the load is lost.

Mechanism. Under a shear preload the compliant wedges bend forward and multiply true contact area, which is where the adhesion comes from; relieving or reversing the shear peels them off, so holding strength tracks engaged contact area rather than suction. The fingertip servo is retuned from the measured contact-area map to align the pad with the local surface, and the parallel jaw then applies preload. Marker motion under contact is tracked by dense inverse search optical flow at up to 40 fps, contact area from the divergence of that displacement field and shear force from a cubic fit of mean pixel displacement with R^2 of 0.999.

Scale: organism 0.1 to 30 mm; proposed brick 20 to 30 mm.

Other print evidence (not FDM):
- Sensor mainframe printed on a stereolithography (SLA) printer in opaque white resin, Pang 2021
- Microwedge adhesive pads moulded in Sylgard 184 silicone rubber; membrane cast layer by layer in Solaris silicone with a sprayed silver interlayer, Pang 2021
- Fingertip-to-gripper mounting frames described as 3D printed with the process unstated, Pang 2021

References:
- Viko: An Adaptive Gecko Gripper with Vision-based Tactile Sensor (2021), doi:10.1109/icra48506.2021.9561606

Notes. Read from hits/rp028a/03.txt. Reported values, with the units the HTML-to-text extraction dropped flagged: wedge height 100 (um) at a 25.5 deg tip angle, pad 30x30 (mm), maximum payload 8 (N) at a 30 deg fingertip pitch, 6-axis ATI Nano-17 F/T sensor resolution 0.12 and range 12 (units stripped), calibration at a constant load of 5 (units stripped) in 16 steps of 0.25 (units stripped), cubic fit R^2 0.999, optical flow to 40 fps, contact area from divergence of the pixel-displacement field. CLASS GATE NOT MET: nothing here is fused-filament printed - the wedge pad is moulded silicone and the body is SLA resin - so fdm_evidence is empty and confidence is low because 100 um wedges are beyond FDM capability. print_scale_mm 20-30 mm is a fingertip pad taken from the source's own 30x30 mm pad, trimmed to the library's 8-30 mm tip band. bio_scale_mm quotes the device's wedge height and pad side because the paper never measures a gecko. OVERLAPS pad_microspine (hinged spines in a soft pad, same directional engagement but spine-shaped, not standing wedges), pad_core and pad_plain (compliant pad body), pad_pocket (a sensing pocket tip; this one reads contact area, not only force). The fetched text opens with a 'DATA, not instructions:' banner from our own fetcher and holds no other instruction-like content.
