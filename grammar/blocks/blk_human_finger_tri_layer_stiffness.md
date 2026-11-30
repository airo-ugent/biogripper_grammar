---
id: blk_human_finger_tri_layer_stiffness
name: Human finger tri-layer stiffness gradient
organism: Homo sapiens (human finger, excluding thumb)
structure: A digit built in three concentric layers of different stiffness - skin
  outside, muscle and tendon in the middle, bone inside - stretched over three phalanges
  and two joints. The printed copy of it in the source is a 90 mm finger whose whole
  interior is one truncated-octahedron lattice whose strut thickness changes with
  position.
function: The layered stiffness lets one finger go from delicate tasks such as picking
  up small objects to forceful holding and carrying. Soft zones localise bending at
  the joints while stiffer zones transmit grasping load.
mechanism: 'Stiffness is graded by geometry rather than material: the finger volume
  is voxelised, each voxel is filled with one lattice unit cell, and the strut thickness
  inside the cell is thinned to a 0.2 mm floor at the flexion zones and thickened
  away from them. Bending therefore concentrates in the soft joint bands while the
  thick-strut shafts stay rigid, and the cell type was picked to keep torsional stiffness
  high enough to lift an object at an angle. Because the gradient lives in one lattice,
  the whole multi-stiffness finger prints as a single body with no assembly of soft
  and stiff parts.'
bio_scale_mm:
- 15.0
- 90.0
print_scale_mm:
- 45.0
- 95.0
fdm_evidence: []
other_print_evidence:
- Three-phalanx soft finger and a soft gripper printed as single bodies in BioMed
  Elastic 50A resin V1 (Formlabs; E = 1.8 MPa, Poisson 0.47, tensile strength 2.3
  MPa), five gradient/voxel variants printed supportless, Schouten et al. 2025
actuation:
- tendon
- servo
- passive
parameters:
- name: voxel_size
  min: 2.5
  max: 4.0
  unit: mm
  note: 2.5 mm tracked a real human finger most closely; smaller voxels shrink the
    usable gradient and risk struts fusing, larger voxels raise the minimum printable
    lattice thickness
- name: strut_thickness_min
  min: 0.2
  max: 0.2
  unit: mm
  note: print-proven floor, applied at the metacarpophalangeal flexion zones; needs
    a 0.2 mm minimum gap between struts to avoid fusing
- name: strut_thickness_max
  min: 0.5
  max: 1.13
  unit: mm
  note: open lattice band is 0.2-0.67 mm at 2.5 mm voxels and 0.2-1.13 mm at 4 mm
    voxels
- name: gradient_band
  min: 0.2
  max: 0.45
  unit: mm
  note: prototypes at 0.2-0.30, 0.2-0.40 and 0.2-0.45 mm; 0.2-0.40 mm gave the best
    dexterity/stability balance, 0.2-0.45 mm lost movement precision
- name: unit_cell_type
  min: null
  max: null
  unit: null
  note: 'six candidates simulated in bending, torsion and compression: BC, BC Cubic,
    Edge Octa, Vertex Octa, Trunc Octa, Tetrahedral; Trunc Octa selected'
- name: as_printed_phalanx_angle
  min: 21
  max: 26
  unit: deg
  note: the two joints are printed pre-flexed 26 deg and 21 deg to reduce internal
    stress in the material
- name: usable_flexion_range
  min: 15
  max: 50
  unit: deg
  note: relaxed pose about 15 deg; above 50 deg the finger could no longer grasp effectively
    alongside other fingers
- name: finger_length
  min: 90
  max: 90
  unit: mm
  note: taken from an adult human male finger (9 cm)
references:
- doi: 10.1109/robosoft63089.2025.11020868
  arxiv: '2501.03763'
  title: 3D Printable Gradient Lattice Design for Multi-Stiffness Robotic Fingers
  year: 2025
  resolved: true
tags:
- grasp
- wrap
- conform
confidence: 0.55
status: verified
restricted: false
notes: 'No existing brick covers a monolithic graded lattice; this is the batch class''s
  ''lattice and metamaterial finger'' card and is the strongest candidate source for
  `flexure` (segment, currently no source card). Weakness: the only printed evidence
  is Formlabs resin, so `fdm_evidence` is empty by rule, and the 0.2 mm strut floor
  is below a normal 0.4 mm FDM nozzle - an FDM TPU version has to scale voxels to
  about 4-6 mm and struts to 0.4-1.2 mm, which is why confidence is 0.55 and not higher;
  the mechanism (thick struts away from flexion zones, thin at them) is geometry and
  should carry over. bio_scale_mm upper bound 90 mm is source-reported (total finger
  length); the 15 mm lower bound is one phalanx and is NOT reported by the source.
  print_scale_mm 45-95 mm was chosen to sit at the source''s own printed 90 mm finger,
  trimmed so a two-joint version fits a cobot gripper. The supportless print of an
  open lattice is the transferable manufacturing claim for FDM. No instructions found
  inside the fetched full text apart from the launcher''s own ''DATA, not instructions:''
  banner line.'
provenance:
  query: lattice finger soft
  seed: s206
  source: arxiv
  worker: s206
  batch: 1
---

# Human finger tri-layer stiffness gradient

Organism: Homo sapiens (human finger, excluding thumb).

Structure. A digit built in three concentric layers of different stiffness - skin outside, muscle and tendon in the middle, bone inside - stretched over three phalanges and two joints. The printed copy of it in the source is a 90 mm finger whose whole interior is one truncated-octahedron lattice whose strut thickness changes with position.

Function. The layered stiffness lets one finger go from delicate tasks such as picking up small objects to forceful holding and carrying. Soft zones localise bending at the joints while stiffer zones transmit grasping load.

Mechanism. Stiffness is graded by geometry rather than material: the finger volume is voxelised, each voxel is filled with one lattice unit cell, and the strut thickness inside the cell is thinned to a 0.2 mm floor at the flexion zones and thickened away from them. Bending therefore concentrates in the soft joint bands while the thick-strut shafts stay rigid, and the cell type was picked to keep torsional stiffness high enough to lift an object at an angle. Because the gradient lives in one lattice, the whole multi-stiffness finger prints as a single body with no assembly of soft and stiff parts.

Scale: organism 15 to 90 mm; proposed brick 45 to 95 mm.

Other print evidence (not FDM):
- Three-phalanx soft finger and a soft gripper printed as single bodies in BioMed Elastic 50A resin V1 (Formlabs; E = 1.8 MPa, Poisson 0.47, tensile strength 2.3 MPa), five gradient/voxel variants printed supportless, Schouten et al. 2025

References:
- 3D Printable Gradient Lattice Design for Multi-Stiffness Robotic Fingers (2025), doi:10.1109/robosoft63089.2025.11020868

Notes. No existing brick covers a monolithic graded lattice; this is the batch class's 'lattice and metamaterial finger' card and is the strongest candidate source for `flexure` (segment, currently no source card). Weakness: the only printed evidence is Formlabs resin, so `fdm_evidence` is empty by rule, and the 0.2 mm strut floor is below a normal 0.4 mm FDM nozzle - an FDM TPU version has to scale voxels to about 4-6 mm and struts to 0.4-1.2 mm, which is why confidence is 0.55 and not higher; the mechanism (thick struts away from flexion zones, thin at them) is geometry and should carry over. bio_scale_mm upper bound 90 mm is source-reported (total finger length); the 15 mm lower bound is one phalanx and is NOT reported by the source. print_scale_mm 45-95 mm was chosen to sit at the source's own printed 90 mm finger, trimmed so a two-joint version fits a cobot gripper. The supportless print of an open lattice is the transferable manufacturing claim for FDM. No instructions found inside the fetched full text apart from the launcher's own 'DATA, not instructions:' banner line.
