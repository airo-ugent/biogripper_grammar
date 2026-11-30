---
id: blk_phalanx_inserts_in_a_compliant_sleeve
name: Phalanx inserts in a compliant sleeve
organism: No organism named in source (finger derived from medical continuum robots);
  a mammalian digit with phalanges inside continuous digital pulp is this scout's
  analogy
structure: 'One continuous bending section of Vytaflex 20A urethane rubber, 32 mm
  long and 7.6 mm wide, wrapping two 3D-printed PLA bones: a medial bone that splits
  the section into two bending segments and a distal bone that terminates the tendon.
  Urethane covers the ventral face of the bones, and a 4.75 mm by 0.076 mm 301 stainless
  strip runs along the dorsal spine.'
function: It bends into a wrap around fruit 17-31 mm across when its single tendon
  is retracted, conforms to the shape, and returns passively. The soft ventral skin
  is the gripping face while the stiff dorsal strip keeps foliage from shoving the
  finger sideways.
mechanism: The inextensible bones cap stretch along the neutral axis, so all elongation
  goes into the hinge windows between them and one line gives piecewise-constant-curvature
  bending. The distal bone is the tendon insertion, so retraction shortens the ventral
  path. The thin dorsal strip barely resists sagittal bending but raises out-of-plane
  stiffness and also adds to retention force.
bio_scale_mm:
- 7.6
- 32.0
print_scale_mm:
- 40.0
- 90.0
fdm_evidence: []
other_print_evidence:
- Medial and distal finger bones in PLA and the 14 mm tendon spool in PLA (process
  stated only as "3D-printed"); bending section of Vytaflex 20A urethane rubber (fabrication
  not stated) - Qiu et al. 2023 (arXiv 2302.03099)
actuation:
- tendon
- servo
- passive
parameters:
- name: bending_section_length
  min: 32
  max: 32
  unit: mm
  note: neutral length chosen so the tip closes on a 31 mm berry without the fingertips
    touching on a 17 mm berry
- name: bending_section_width
  min: 7.6
  max: 7.6
  unit: mm
  note: as built
- name: elastomer_hardness
  min: 20
  max: 20
  unit: Shore A
  note: Vytaflex 20A
- name: bones_per_finger
  min: 2
  max: 2
  unit: count
  note: one medial bone dividing the section into two bending segments plus one distal
    tendon anchor
- name: dorsal_stiffener_thickness
  min: 0.076
  max: 0.076
  unit: mm
  note: 301 stainless strip on the spine
- name: dorsal_stiffener_length
  min: 4.75
  max: 4.75
  unit: mm
  note: short strip, not a full-length backbone
- name: finger_mount_radius
  min: 22
  max: 22
  unit: mm
  note: finger base distance from the gripper axis
- name: open_angle
  min: 60
  max: 60
  unit: deg
  note: keeps the fingers outside the 80 degree camera cone
references:
- doi: null
  arxiv: '2302.03099'
  title: Tendon-Driven Soft Robotic Gripper with Integrated Ripeness Sensing for Blackberry
    Harvesting
  year: 2023
  resolved: true
tags:
- grasp
- wrap
- conform
- stiffen
- reach
confidence: 0.8
status: verified
restricted: false
notes: 'OVERLAP: engineering sibling of blk_cable_underactuated_soft_bending_finger;
  the stiff-inserts-in-a-compliant-matrix idea overlaps blk_fin_ray and blk_armadillo_osteoderm_island_skin,
  and the frictional ventral face overlaps blk_pad_plain (mammalian digital pulp).
  New content: discrete printed bones that set the number of bending segments in one
  cast or bonded sleeve, plus a short thin dorsal strip as a cheap way to get bending
  anisotropy and extra retention force. SCALES: no organism is named, so bio_scale_mm
  carries the source''s own finger (7.6 mm wide by 32 mm long); print_scale_mm is
  my proposal, the same two-bone topology scaled up to a 40-90 mm cobot cleaning finger
  so the wrap envelope covers curved surfaces rather than 17-31 mm berries. PROCESS:
  source says only "3D-printed PLA", so the prints are listed under other_print_evidence.
  The printed bones also carry the ventral urethane friction skin, which is the part
  a template would have to reproduce by two-material printing or bonding.'
provenance:
  query: servo-driven soft gripper
  seed: v016
  source: arxiv
  worker: v016
  batch: 2
---

# Phalanx inserts in a compliant sleeve

Organism: No organism named in source (finger derived from medical continuum robots); a mammalian digit with phalanges inside continuous digital pulp is this scout's analogy.

Structure. One continuous bending section of Vytaflex 20A urethane rubber, 32 mm long and 7.6 mm wide, wrapping two 3D-printed PLA bones: a medial bone that splits the section into two bending segments and a distal bone that terminates the tendon. Urethane covers the ventral face of the bones, and a 4.75 mm by 0.076 mm 301 stainless strip runs along the dorsal spine.

Function. It bends into a wrap around fruit 17-31 mm across when its single tendon is retracted, conforms to the shape, and returns passively. The soft ventral skin is the gripping face while the stiff dorsal strip keeps foliage from shoving the finger sideways.

Mechanism. The inextensible bones cap stretch along the neutral axis, so all elongation goes into the hinge windows between them and one line gives piecewise-constant-curvature bending. The distal bone is the tendon insertion, so retraction shortens the ventral path. The thin dorsal strip barely resists sagittal bending but raises out-of-plane stiffness and also adds to retention force.

Scale: organism 7.6 to 32 mm; proposed brick 40 to 90 mm.

Other print evidence (not FDM):
- Medial and distal finger bones in PLA and the 14 mm tendon spool in PLA (process stated only as "3D-printed"); bending section of Vytaflex 20A urethane rubber (fabrication not stated) - Qiu et al. 2023 (arXiv 2302.03099)

References:
- Tendon-Driven Soft Robotic Gripper with Integrated Ripeness Sensing for Blackberry Harvesting (2023), arXiv:2302.03099

Notes. OVERLAP: engineering sibling of blk_cable_underactuated_soft_bending_finger; the stiff-inserts-in-a-compliant-matrix idea overlaps blk_fin_ray and blk_armadillo_osteoderm_island_skin, and the frictional ventral face overlaps blk_pad_plain (mammalian digital pulp). New content: discrete printed bones that set the number of bending segments in one cast or bonded sleeve, plus a short thin dorsal strip as a cheap way to get bending anisotropy and extra retention force. SCALES: no organism is named, so bio_scale_mm carries the source's own finger (7.6 mm wide by 32 mm long); print_scale_mm is my proposal, the same two-bone topology scaled up to a 40-90 mm cobot cleaning finger so the wrap envelope covers curved surfaces rather than 17-31 mm berries. PROCESS: source says only "3D-printed PLA", so the prints are listed under other_print_evidence. The printed bones also carry the ventral urethane friction skin, which is the part a template would have to reproduce by two-material printing or bonding.
