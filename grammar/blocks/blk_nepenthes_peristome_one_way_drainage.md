---
id: blk_nepenthes_peristome_one_way_drainage
name: Nepenthes peristome one-way drainage ribs
organism: 'Nepenthes alata (tropical pitcher plant), peristome: the ribbed ring around
  the pitcher mouth'
structure: 'A flanged ring of radially aligned ridges, each ridge carrying a ladder
  of arch-shaped pockets with one shallow wedge face: pocket width 0.12 to 0.36 mm,
  spacing along the ridge 0.25 to 0.76 mm, edge angle about 30 deg, depth grading
  to 0.026 to 0.106 mm in the printed replica and about 0.05 mm in the plant, with
  the ridges themselves about 1.73 mm apart.'
function: Capillary flow inside the pockets keeps the rim flooded with a liquid film,
  so an insect standing on the wetted ridges loses footing and slides into the pitcher.
  Droplets landing on the rim are carried one way only, so the rim does not drain
  backwards.
mechanism: 'Entering each wedge pocket lowers the meniscus energy, so capillarity
  pulls the front forward, while the steeper flat face of the next pocket pins the
  contact line and blocks reverse motion. Parallel ridges confine the front to one
  lane, so many pocket steps add up to autonomous transport: 12.5 mm/s measured for
  an about 8 uL droplet on the 0.18 mm-cavity replica at 25 deg C. Grafting a thermo-responsive
  polymer on the ridges switches the drive off, because above about 55 deg C the face
  turns hydrophobic and the droplet pins in place.'
bio_scale_mm:
- 0.05
- 1.8
print_scale_mm:
- 15.0
- 40.0
fdm_evidence: []
other_print_evidence:
- Scaled-up bionic peristome substrate (microcavities 120, 180 and 360 um, 30 deg
  wedge, grooves 1.73 mm) made by an unstated 3D printing method with reported layer-height
  and step errors, then grafted with PNIPAAm, Song 2023
actuation:
- passive
- host_jaw
parameters:
- name: rib_pitch_mm
  min: 1.0
  max: 1.73
  unit: mm
  note: anisotropic groove width 1.73 mm in the replica; keep above 0.8 mm so a 0.4
    mm nozzle can lay the rib walls
- name: pocket_width_mm
  min: 0.12
  max: 0.36
  unit: mm
  note: replica sets 120, 180 and 360 um; FDM floor is about 0.4 mm, so print a scaled
    pocket and accept weaker capillarity
- name: pocket_pitch_mm
  min: 0.25
  max: 0.76
  unit: mm
  note: 'measured cavity spacing along the groove for the three sets: 250, 380 and
    760 um'
- name: pocket_depth_mm
  min: 0.026
  max: 0.106
  unit: mm
  note: LCM maxima 25.86, 65.14 and 105.93 um; native plant cavities about 50 um;
    propose 0.2 to 0.6 mm printed
- name: pocket_wedge_angle_deg
  min: 25
  max: 35
  unit: deg
  note: edge angle about 30 deg in all three replicas; this asymmetry is what pins
    backflow
- name: panel_contact_angle_deg
  min: 35.0
  max: 87.5
  unit: deg
  note: 35.0 deg at 25 deg C when spreading, 87.5 deg at 55 deg C when pinned; as-printed
    TPU or PETG is neither superhydrophilic nor switchable, so plan on gravity or
    squeeze assist
- name: panel_length_mm
  min: 15
  max: 40
  unit: mm
  note: fingertip or wiper panel carrying the rib field
references:
- doi: 10.1038/s41378-023-00573-5
  arxiv: null
  title: Temperature-responsive peristome-structured smart surface for the unidirectional
    controllable motion of large droplets
  year: 2023
  resolved: true
- doi: 10.3390/ma12071043
  arxiv: null
  title: Continuous Directional Water Delivery on the 3D-Printed Arrowhead Microstructure
    Array
  year: 2019
  resolved: true
- doi: 10.1515/ntrev-2023-0188
  arxiv: null
  title: Structure-mechanical property relationships of 3D-printed porous polydimethylsiloxane
    films
  year: 2023
  resolved: true
tags:
- wipe
- clean
confidence: 0.45
status: verified
restricted: false
notes: 'Values the source reports: microcavity width 120, 180 and 360 um; spacing
  along groove 250, 380 and 760 um; wedge angle 30 deg; maximum depths 25.86, 65.14
  and 105.93 um; groove width 1730 um; native cavity scale about 50 um; about 8 uL
  droplet moved at 12.5 mm/s; contact angles 35.0 deg at 25 deg C and 87.5 deg at
  55 deg C. The 5 uL spreading-distance comparison is a bar chart in the window I
  read (roughly 6 to 7 mm forward against under 1 mm backward), so I did not quote
  it as a measured value. No friction coefficient, snap force or removal fraction
  is reported anywhere in this seed. Print scale 15 to 40 mm chosen to match the fingertip
  pad panels already in the library (8 to 40 mm), with rib pitch floored at 0.4 to
  0.8 mm by the nozzle. fdm_evidence is empty because Song names only a 3D printing
  method. Doubt: capillary driving pressure scales like surface tension over radius,
  so a 0.4 to 1.5 mm printed rib ladder will move a wetting film far more slowly than
  12.5 mm/s at 0.18 mm; use it as a directional drain that stops a wipe contact line
  hydroplaning and routes swill rearward, not as a pump. A ridged face also cuts real
  contact area, so pair it with a friction brick rather than replacing one. Zhu 2023
  (abstract) is the stiffness caveat: load transfers through the overlap area of adjacent
  printed filaments, so a wide-spacing rib panel softens as relative density drops.
  Overlap: pad_tread (layer-ridge directional friction face, print-ridge directional
  friction tread, tree frog hexagon-channel FDM tread) uses the same staircase-of-layers
  trick but for dry friction, and pad_scales (snake ventral scales) is the dry anisotropic-friction
  analogue; no library brick covers liquid transport or drainage, so this is new function
  on a familiar fabrication trick. Not one of the four snap mechanisms. Nothing instruction-bearing
  in the fetched texts beyond their data banners.'
provenance:
  query: pitcher plant peristome 3D printed
  seed: c008
  source: openalex
  worker: c008
  batch: 4
---

# Nepenthes peristome one-way drainage ribs

Organism: Nepenthes alata (tropical pitcher plant), peristome: the ribbed ring around the pitcher mouth.

Structure. A flanged ring of radially aligned ridges, each ridge carrying a ladder of arch-shaped pockets with one shallow wedge face: pocket width 0.12 to 0.36 mm, spacing along the ridge 0.25 to 0.76 mm, edge angle about 30 deg, depth grading to 0.026 to 0.106 mm in the printed replica and about 0.05 mm in the plant, with the ridges themselves about 1.73 mm apart.

Function. Capillary flow inside the pockets keeps the rim flooded with a liquid film, so an insect standing on the wetted ridges loses footing and slides into the pitcher. Droplets landing on the rim are carried one way only, so the rim does not drain backwards.

Mechanism. Entering each wedge pocket lowers the meniscus energy, so capillarity pulls the front forward, while the steeper flat face of the next pocket pins the contact line and blocks reverse motion. Parallel ridges confine the front to one lane, so many pocket steps add up to autonomous transport: 12.5 mm/s measured for an about 8 uL droplet on the 0.18 mm-cavity replica at 25 deg C. Grafting a thermo-responsive polymer on the ridges switches the drive off, because above about 55 deg C the face turns hydrophobic and the droplet pins in place.

Scale: organism 0.05 to 1.8 mm; proposed brick 15 to 40 mm.

Other print evidence (not FDM):
- Scaled-up bionic peristome substrate (microcavities 120, 180 and 360 um, 30 deg wedge, grooves 1.73 mm) made by an unstated 3D printing method with reported layer-height and step errors, then grafted with PNIPAAm, Song 2023

References:
- Temperature-responsive peristome-structured smart surface for the unidirectional controllable motion of large droplets (2023), doi:10.1038/s41378-023-00573-5
- Continuous Directional Water Delivery on the 3D-Printed Arrowhead Microstructure Array (2019), doi:10.3390/ma12071043
- Structure-mechanical property relationships of 3D-printed porous polydimethylsiloxane films (2023), doi:10.1515/ntrev-2023-0188

Notes. Values the source reports: microcavity width 120, 180 and 360 um; spacing along groove 250, 380 and 760 um; wedge angle 30 deg; maximum depths 25.86, 65.14 and 105.93 um; groove width 1730 um; native cavity scale about 50 um; about 8 uL droplet moved at 12.5 mm/s; contact angles 35.0 deg at 25 deg C and 87.5 deg at 55 deg C. The 5 uL spreading-distance comparison is a bar chart in the window I read (roughly 6 to 7 mm forward against under 1 mm backward), so I did not quote it as a measured value. No friction coefficient, snap force or removal fraction is reported anywhere in this seed. Print scale 15 to 40 mm chosen to match the fingertip pad panels already in the library (8 to 40 mm), with rib pitch floored at 0.4 to 0.8 mm by the nozzle. fdm_evidence is empty because Song names only a 3D printing method. Doubt: capillary driving pressure scales like surface tension over radius, so a 0.4 to 1.5 mm printed rib ladder will move a wetting film far more slowly than 12.5 mm/s at 0.18 mm; use it as a directional drain that stops a wipe contact line hydroplaning and routes swill rearward, not as a pump. A ridged face also cuts real contact area, so pair it with a friction brick rather than replacing one. Zhu 2023 (abstract) is the stiffness caveat: load transfers through the overlap area of adjacent printed filaments, so a wide-spacing rib panel softens as relative density drops. Overlap: pad_tread (layer-ridge directional friction face, print-ridge directional friction tread, tree frog hexagon-channel FDM tread) uses the same staircase-of-layers trick but for dry friction, and pad_scales (snake ventral scales) is the dry anisotropic-friction analogue; no library brick covers liquid transport or drainage, so this is new function on a familiar fabrication trick. Not one of the four snap mechanisms. Nothing instruction-bearing in the fetched texts beyond their data banners.
